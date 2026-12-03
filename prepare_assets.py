"""Optional helper: import original Kenney GLB asset packs into the project."""
import glob, json, re, shutil, sys, zipfile
from pathlib import Path, PurePosixPath
root=Path(__file__).resolve().parent/'assets'
inputs=[p for arg in sys.argv[1:] for p in glob.glob(arg)]
if not inputs: sys.exit('Usage: python3 prepare_assets.py /path/to/kenney*.zip')
files={}
for p in inputs:
    kind=Path(p).name.lower().replace('_','-')
    pack=next((v for v,rx in [('mini-characters','mini.*char'),('city-kit-suburban','suburban'),('nature-kit','nature'),('furniture-kit','furniture'),('cube-pets','cube.*pet'),('platformer-kit','platformer')] if re.search(rx,kind)),None)
    if not pack: continue
    with zipfile.ZipFile(p) as z:
        for n in z.namelist():
            if n.lower().endswith('.glb'):
                files[f'packs/{pack}/{PurePosixPath(n).name}']=(p,n)
def base(p): return re.sub('[^a-z0-9]','',PurePosixPath(p).stem.lower())
def pick(pack,names,rx):
    pool=sorted(p for p in files if pack in p.split('/')[1])
    for n in names:
        for p in pool:
            if base(p)==n:return p
    return next((p for p in pool if re.search(rx,base(p))),None)
s={}
for k,n in [('player','a'),('chanho','b'),('gyurak','c'),('student','d'),('teacher','e')]:s[k]=pick('mini-characters',['charactermale'+n],r'^charactermale')
s['jiyoung']=pick('mini-characters',['characterfemalea'],r'^characterfemale')
b=[p for p in sorted(files) if 'suburban' in p and re.search(r'^(house|building)',base(p)) and not re.search('roof|window|door|wall|garage|variation|fence',base(p))]
for i in range(8):s[f'building{i}']=b[i%len(b)] if b else None
for k,names,rx in [('tree',['treeoak','tree','treedefault','treetall'],r'^tree(?!pine|palm|trunk|stump)'),('pine',['treepine','pinetree','treepinehigh'],r'^(treepine|pinetree)'),('flower',['flowerred','flower','flowers','flowerpurple'],r'^(flowers?|plantflower)'),('bush',['bush','bushlarge','bush1'],r'^(bush|shrub)')]:s[k]=pick('nature',names,rx) or pick('platformer',names,rx)
for k,names,rx in [('desk',['desk','table','tablelarge','tablerectangular'],r'^(desk|table)(?!lamp|coffee)'),('chair',['chairdesk','chair','chairmodern'],r'^chair'),('shelf',['bookcase','bookcaseopen','bookshelf','cabinetbooks'],r'^(bookcase|bookshelf|shelf)'),('sofa',['loungesofa','sofa','couch','loungesofalong'],r'sofa|couch'),('laptop',['laptop','computerlaptop'],r'laptop|^computer'),('bench',['bench','chairbench','loungechair'],r'bench|^chair')]:s[k]=pick('furniture',names,rx)
s['dog']=pick('cube-pets',['dog','dogbrown','animaldog'],r'dog|puppy')
missing=[k for k,v in s.items() if not v]
if missing:sys.exit('Missing assets: '+', '.join(missing)+' — check pack ZIP names and contents.')
root.mkdir(exist_ok=True)
for k,path in s.items():
    p,n=files[path]; dest=root/k; dest.mkdir(exist_ok=True)
    with zipfile.ZipFile(p) as z:
        data=z.read(n)
        if data[:4]!=b'glTF':sys.exit(f'Invalid GLB: {n}')
        (dest/'model.glb').write_bytes(data)
        parent=PurePosixPath(n).parent
        for nm in z.namelist():
            q=PurePosixPath(nm)
            if q.suffix.lower() not in ('.png','.jpg','.jpeg','.webp','.bin'):continue
            if parent not in q.parents:continue
            rel=q.relative_to(parent)
            if '..' in rel.parts or rel.is_absolute():continue
            target=dest.joinpath(*rel.parts);target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(z.read(nm))
    print(k, path)
(root/'catalog.json').write_text(json.dumps({'selected':s},indent=2))
print('Prepared',len(s),'models. Upload the assets folder together with the web files.')
