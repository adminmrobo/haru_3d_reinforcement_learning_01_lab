# EP.10 Genspark 이미지 프롬프트 — 정답 대신 꿀 한 방울 (강화학습)

모든 그림 공통: 16비트 RPG 픽셀아트, 16:9, **그림 안에 글자·숫자·로고 없음**(말은 페이지 말풍선으로).
**참고 그림을 같이 올립니다.** `docs/refs/`의 ref_haru · ref_fruitfly · ref_jupanbot_v2 · ref_doctor를 첨부합니다.

> **2026-11-29 고침 — 박사가 할아버지로 나온 일**: 처음 판 꼬리에는 박사 외모를 적지 않고 "참고 그림대로"라고만 써서, 참고 그림이 반영되지 않으면 그림 모델이 흔한 '흰머리 노교수'로 채웠습니다(만화 2장·4장, 만약 A, 만약 B 갇힘). 꼬리에 정본 외모(중년, 검은 삐친 머리 + 앞머리 흰 줄, 짧은 꽁지머리, 청록 사각 안경, 검은 조끼·넥타이 + 흰 가운)를 적고 "노인 금지"를 넣었습니다. 위 네 장은 다시 생성해 넣었습니다(2026-11-29). 홈 썸네일에도 노교수가 남아 있어 당분간 표지를 썸네일로 쓰고, 아래 9번 지시문(박사 조건 추가)으로 다시 생성합니다.
저장 이름은 장마다 적었습니다. 그림을 넣은 뒤 페이지 빌드를 다시 돌리면 임시 그림 자리가 바뀝니다. 파일마다 꼬리까지 붙은 완성본은 `docs/genspark_prompts/*.txt`에 있습니다.

## 무엇에 쓰나

| 그림 | 쓰는 곳 |
|---|---|
| 표지 | 머리글 오른쪽, 2층 실험대 들어가기 |
| 만화 1~4장 | 0번 파트 '만화로 보는 상황' (말하는 사람: 박사 → 초파리 → 주판봇 → 하루) |
| 만약 A · 만약 B(갇힘) · 만약 B(호기심) | 6번 파트 '탐험 — 두 가지 만약'의 세 카드 |
| 홈 썸네일 | 홈 막대 카드 |

## 공통 꼬리 (매 프롬프트 끝에 붙임)

```
16-bit SNES-era RPG pixel art, crisp hard pixel edges, limited palette, clean dark outlines, soft dithering, no anti-aliasing blur, no text, no letters, no numbers, no logos, no watermark. 16:9.
Keep each character identical to the attached reference sheets.
Characters (keep exactly):
- HARU: young woman lab assistant, long straight pink hair with navy-blue streaks, two hair buns on top, one ahoge strand, big blue eyes, lavender hoodie under a white lab coat.
- FRUIT FLY RESEARCHER: anthropomorphic fruit fly, big red compound eyes, blue-and-gold helmet, two pink and blue curly antenna cables, translucent wings, black body in a white lab coat. In this episode it flies freely through the air.
- JUPANBOT: boxy beige retro robot, CRT monitor head with a green screen showing a simple pixel face, short thin antenna with a small dark-brown tip, gray segmented arms, tank treads, holding a wooden abacus.
- THE DOCTOR: middle-aged man (NOT an old man: no white or gray hair, no beard, no wrinkles), spiky black hair with one white streak at the front and a short low ponytail, thick dark eyebrows, teal rectangular glasses, calm smile, black vest and dark tie under a white lab coat.
- X1, X2, X3 (mystery newcomers, pure black silhouettes, only white curved smiling eyes and pink blush visible):
  X1 = girl with a long ponytail and a pink ribbon bow; X2 = person with a beret and teal round glasses; X3 = small hooded cloak with cat ears and two gold pom-pom drawstrings.
```

## 1. 표지

저장: `images/cover.webp (960×540)`

```
Wide cover illustration inside a bright white 3D coordinate lab room: a cream floor with a light-gray grid seen from a high three-quarter angle. Three thick axes rise from one floor corner: a red-orange axis to the right, a green axis straight up, a blue axis to the left, with the black silhouettes X1, X2, X3 standing at the axis tips. Between the axes floats a see-through 3D lattice of small glowing dots, like a cube-shaped jungle gym of light. A vertical wall of silvery spider web cuts through the middle of the lattice, with one small round hole near the top. Behind the web, at the far top corner of the lattice, a big glowing golden honey drop shines. The FRUIT FLY RESEARCHER flies through the lattice leaving two trails: a messy tangled gray trail that ends stuck in the web, and a clean bright golden trail that slips through the hole and reaches the honey. Foreground left: HARU points at the golden trail with sparkling eyes. Foreground right: JUPANBOT flicks its wooden abacus, beads glowing. Cheerful, adventurous, educational mood.
```
(+ 공통 꼬리)

## 2. 만화 1장 — 박사가 꿀을 숨김

저장: `images/comic/c1_hide.webp`

```
Comic panel. In the bright white second-floor lab, THE DOCTOR secretly places one big glowing golden honey drop at the far top corner of a large see-through cube made of glowing dot lattice, with a mischievous finger-to-lips gesture. HARU watches from the doorway, curious. Leave empty space at the top for a speech bubble.
```
(+ 공통 꼬리)

## 3. 만화 2장 — 길을 모르는 초파리

저장: `images/comic/c2_lost.webp`

```
Comic panel. Inside the glowing dot lattice, the FRUIT FLY RESEARCHER flies around confused, swirly dizzy lines around its head, one wing tangled in a silvery spider web wall. A long messy looping gray trail shows where it wandered. The golden honey glows faintly far away, out of its sight. Comedic, slightly frustrated mood. Leave empty space at the top. Only HARU, JUPANBOT, the FRUIT FLY RESEARCHER and X1, X2, X3 may appear. If the Doctor is drawn, he must match THE DOCTOR exactly (middle-aged, black spiky hair with one white streak, teal glasses) — never an elderly white-haired scientist.
```
(+ 공통 꼬리)

## 4. 만화 3장 — 주판봇의 빈 주판

저장: `images/comic/c3_abacus.webp`

```
Comic panel. JUPANBOT rolls in on its treads holding up a very wide wooden abacus with many rods; all beads sit at the starting side, nothing counted yet. Its green screen face shows a determined pixel smile. HARU leans in, excited, and the FRUIT FLY RESEARCHER (with a small bandage on one wing) looks at the abacus with a doubtful hand on its chin. Leave empty space at the top.
```
(+ 공통 꼬리)

## 5. 만화 4장 — 좌표 격자가 자라남

저장: `images/comic/c4_grid.webp`

```
Comic panel. HARU stands in the center with arms spread wide and sparkling eyes. Behind her, the glowing dot lattice grows across the white floor into a large 3D coordinate grid, and three thick axes in red-orange, green (up) and blue rise from one corner. Tiny arrows begin to appear above the dots, all pointing in random directions. The FRUIT FLY RESEARCHER hovers at the start corner, ready to fly. The silhouettes X1, X2, X3 peek in from the edges. If the Doctor is drawn, he must match THE DOCTOR exactly (middle-aged, black spiky hair with one white streak, teal glasses) — never an elderly gray-haired scientist.
```
(+ 공통 꼬리)

## 6. 만약 A — 꿀이 하나뿐인 세계 (6번 파트 왼쪽 카드)

저장: `images/if_a.webp`

```
Single scene. A glowing dot lattice cube with only one big golden honey drop at the far top corner and a silvery spider web wall with one hole. Every dot that has not been visited yet glows with a soft sparkle like an unopened present. The FRUIT FLY RESEARCHER, with eager curious eyes, flies toward the sparkling unvisited dots, leaving a neat exploring trail. HARU, small in the corner, gives a thumbs-up. Calm, hopeful mood. If the Doctor is drawn, he must match THE DOCTOR exactly (middle-aged, black spiky hair with one white streak, short low ponytail) — never an elderly white-haired scientist.
```
(+ 공통 꼬리)

## 7. 만약 B — 출발 옆 작은 꿀 (6번 파트 가운데 카드)

저장: `images/if_b_trap.webp`

```
Single scene. Near the starting corner of the glowing dot lattice cube, just two steps away, a tiny honey drop glows. The FRUIT FLY RESEARCHER sits happily licking the tiny drop with a satisfied, sleepy face, going back and forth along a very short worn trail between the start corner and the tiny drop. Far away at the top corner, behind a silvery spider web wall with a hole, the big golden honey drop glows, completely unnoticed. JUPANBOT nearby flicks its abacus with a worried screen face. Gently comedic mood. If the Doctor is drawn, he must match THE DOCTOR exactly (middle-aged, black spiky hair with one white streak, teal glasses, no goggles) — never an elderly white-haired scientist.
```
(+ 공통 꼬리)

## 8. 만약 B — 호기심 초파리 (6번 파트 오른쪽 카드)

저장: `images/if_b_curious.webp`

```
Single scene. Same lattice cube with the tiny honey drop near the start corner. This time the FRUIT FLY RESEARCHER wears small explorer goggles pushed up on its helmet and has bright excited sparkly eyes; it glances at the tiny drop but flies past it, imagining that every unknown dot hides a treasure (small thought bubbles with treasure chest pictograms). Its golden trail slips through the hole in the spider web and reaches the big golden honey at the top corner. HARU cheers below. Triumphant mood.
```
(+ 공통 꼬리)

## 9. 홈 썸네일

저장: `thumbs/haru_lab/ep10.webp (960 폭, 홈 저장소)`

```
Square-ish thumbnail composition, 16:9. Big and simple: on a white grid floor, a glowing dot lattice cube; a bold golden flight trail zigzags from the bottom-left corner through a hole in a silvery spider web to a big glowing golden honey drop at the top-right corner. The FRUIT FLY RESEARCHER flies along the trail with a happy face. HARU's upper body in the lower left corner, pointing and smiling. Strong contrast, readable at small size. If the Doctor is drawn, he must match THE DOCTOR exactly (middle-aged, black spiky hair with one white streak, teal glasses) — never an elderly white-haired scientist.
```
(+ 공통 꼬리)

## 점검

- [ ] 9장 모두 글자·숫자·워터마크 없음 (생기면 다시 생성하거나 지움)
- [ ] 하루 원형(분홍 생머리 + 남색 줄, 번 2개, 바보털, 파란 눈, 라벤더 후드티 + 흰 가운) 유지
- [ ] 초파리 연구원·주판봇·박사가 참고 그림과 같은 얼굴·옷
- [ ] 축이 보이는 그림은 x 주황빨강 · y 초록(위) · z 파랑
- [ ] 만약 B 두 장에서 작은 꿀은 출발 모서리 가까이, 큰 꿀은 거미줄 구멍 너머 먼 모서리
