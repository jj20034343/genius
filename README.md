# 시내버스말고 메타버스 — V10 Campus Garden / Game Asset Edition

V9의 KUS-TUDY 게임 로직을 유지하고 주요 그래픽을 실제 게임용 GLB 리소스로 교체한 버전입니다. Three.js r180 / GLTFLoader / SkeletonUtils / AnimationMixer를 사용합니다. 주요 모델은 Kenney Mini Characters, City Kit (Suburban), Nature Kit, Furniture Kit, Cube Pets의 공개 CC0 리소스를 실행 시 불러옵니다. 기존의 도형 기반 사람·건물·나무·책상·의자·소파·책장·강아지 렌더링은 사용하지 않습니다. 실내 벽·바닥·안내판·그림 칠판 및 일부 소품은 Three.js 기본 메시를 사용합니다.

## 실행 및 배포
1. ZIP을 풀고 내부 파일과 `icons/` 폴더를 기존 GitHub 공개 저장소 최상위에 업로드합니다. `index.html`, `app.js`, **`models.js`**, `sw.js` 모두 덮어씁니다.
2. Settings → Pages → Deploy from a branch → main / (root) → Save.
3. Pages에서 표시되는 HTTPS 주소에 접속합니다. 첫 접속에서는 모델 로딩 진행률을 표시합니다. 완료 후 입장 버튼이 활성화됩니다. 이전 버전이 보이면 사이트를 강력 새로고침하거나 시크릿 창에서 열어 보세요.
4. iPhone에서는 Safari에서 열고 공유 → 홈 화면에 추가. PC는 최신 Chrome/Edge/Safari 사용.
5. 로컬 확인: 압축 푼 폴더에서 `python3 -m http.server 8000` 실행 후 `http://localhost:8000/` 접속. 파일 앱 미리보기 또는 file:// 실행은 지원하지 않습니다.

## 모델 로딩 및 제한 사항
- Three.js 및 addon은 jsDelivr r180 CDN에서 가져옵니다. 모델 목록은 Hidencod/tge-assets 공개 카탈로그에서 가져오며, GitHub Pages → jsDelivr → raw GitHub 순서로 GLB를 요청합니다. 애니메이션이 없는 캐릭터는 별도 Kenney GLB 공개 미러도 시도합니다.
- 현재 제작 환경의 DNS 제한으로 실제 GLB 바이너리를 내려받지 못했습니다. ZIP에는 모델 바이너리가 포함되어 있지 않습니다. 인터넷 접속 및 외부 호스트의 정상 응답이 필요합니다. 외부 URL, CORS, 파일 형식 및 실제 렌더링은 브라우저에서 검증되지 않았습니다.
- GLB가 로드되지 않으면 시작 화면에 오류를 표시합니다. 도형으로 대체하지 않습니다. 모델 목록/바이너리를 로컬에 두고 싶다면 아래의 보조 방법을 사용할 수 있습니다.
- 캐릭터 애니메이션의 idle/walk 클립은 로딩 과정에서 검사하고, 달리기·점프·착석·인사는 제공된 클립을 찾아 연결합니다. 특정 행동 클립이 없으면 idle 또는 유사 클립으로 표시될 수 있습니다. 모델 방향, 크기, 의자 착석 위치와 아이폰 성능은 실제 플레이 테스트가 필요합니다.
- `models.js`에서 에셋 선택, 크기, 방향을 수정할 수 있습니다. 실제 모델 모양은 공개 에셋에 따라 달라집니다. 상용 게임의 원본 모델을 사용하지 않습니다.
- PWA 설치는 지원 브라우저 및 HTTPS 배포에서 가능합니다. 최초 CDN 로딩과 GLB 로딩에는 네트워크가 필요하며 완전한 오프라인 실행은 보장하지 않습니다.

## 기존 기능
8개 건물 및 각 실내 공간, 미니맵, 건물 지도/빠른 이동, 사용자 이름, 찬호·규락·지영 NPC, 주제별 대화, 야외 산책 NPC, 걷기/달리기/점프/인사/착석/커피/강아지/꽃/피크닉, 노트북 보고서 초안, 학습 수첩과 11주 기록, 프롬프트 비교, 칠판 그리기(색/굵기/지우개/되돌리기/저장), AI 윤리 퀴즈, 카페 주문, 농구 미니게임, 회의 체크리스트, 메모. 개인 체험형이며 보고서 실제 제출·AI API·실시간 멀티플레이 기능은 아닙니다.

PC: WASD/방향키, 마우스 드래그, E 상호작용, Space 점프, Shift/R 달리기, F 인사, V 시점, M 지도, Q 행동. 모바일: 조이스틱, 터치 드래그, 화면 버튼.

## 선택사항: 직접 다운로드한 모델 사용
Kenney 공식 사이트에서 Mini Characters, City Kit (Suburban), Nature Kit, Furniture Kit, Cube Pets ZIP을 내려받아 같은 폴더의 `prepare_assets.py`를 사용해 모델을 준비할 수 있습니다. Python 3만 필요합니다.
`python3 prepare_assets.py ~/Downloads/kenney*.zip`
생성된 `assets/` 폴더를 프로젝트에 함께 배포하면 우선 로컬 모델을 읽습니다. 공식 ZIP의 이름과 파일 배치가 다르면 스크립트가 누락 모델을 표시합니다. 직접 받은 파일의 텍스처도 복사하도록 구성했습니다.

## Credits
- Kenney, CC0 1.0: https://kenney.nl/assets/mini-characters ; https://kenney.nl/assets/city-kit-suburban ; https://kenney.nl/assets/nature-kit ; https://kenney.nl/assets/furniture-kit ; https://kenney.nl/assets/cube-pets
- Public asset mirror: https://github.com/Hidencod/tge-assets ; https://huggingface.co/datasets/rxr1/kenney-glb
- Three.js r180, MIT: https://github.com/mrdoob/three.js/blob/r180/LICENSE

검증: JS 문법, ZIP 무결성, 모델 선택 로직의 예시 목록 테스트. 실제 브라우저 실행, CDN/GLB 응답, 모델 애니메이션 및 모바일은 미검증입니다.
