**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 조수 하루의 3차원 실험실 · EP.10 — 정답 대신 꿀 한 방울

> 지도학습(EP.07, 정답 있음) → 비지도학습(EP.09, 정답 없음) → **강화학습(정답 대신 보상)**. 초파리가 X1·X2·X3 세 축의 격자 공간을 날며, 아무도 정답을 알려 주지 않아도 보상만으로 꿀 가는 길을 배웁니다.

- 페이지: `index.html` (GitHub Pages, 한 파일) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/
- 진행: 조수 하루 · 초파리 연구원(에이전트, 직접 날며 시행착오) · 주판봇(Q표 기록 담당) · 박사(만화, 꿀을 숨긴 출제자) · 미공개 식구 X1·X2·X3(실루엣)는 세 축의 주인
- 질문: **정답 없이 보상만 받아도 길을 배울 수 있을까?**

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 실험 세계

| 항목 | 값 |
|---|---|
| 공간 | 7 × 7 × 7 격자점 343곳. X1 = x, X2 = y(높이), X3 = z |
| 출발 · 꿀 | (0, 0, 0) → (6, 6, 6), 최단 18걸음 |
| 행동 | x·y·z 방향으로 ±1 (6가지), 벽에 부딪히면 제자리 |
| 보상 | 꿀 +1(끝) · 거미줄 −1(끝) · 한 걸음 −0.01 |
| 거미줄 | x = 3 평면 전체, 구멍 하나 (3, 5, 1) |
| 학습 | 표 방식 Q-러닝, α 0.5 · γ 0.95, 600회, 시드 0~4 |

## 첫 실행 결과 (시드 5개 평균, `tools/experiment.py`)

| 무엇 | 값 |
|---|---|
| 무작위 비행 | 평균 35.9걸음 만에 끝, 200번 중 꿀 도착 0%, 거미줄에 걸림 100% |
| Q-러닝 학습 뒤 (ε 0) | 평균 **18.0걸음**(최단과 같음), 성공 **100%** |
| 최근 20회 성공률이 처음 90%를 넘은 회차 | 230 · 290 · 278 · 261 · 237 → 평균 **259.2회** |
| ε별 마지막 100회 평균 누적 보상(학습 중) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 두 가지 '만약' (6번 파트 '탐험')

**만약 A — 꿀이 하나뿐인 세계** (위 표). Q를 0에서 시작하면 한 걸음마다 −0.01이라, 아직 안 가 본 길(0)이 가 본 길보다 좋아 보여 초파리가 저절로 돌아다닙니다. 그래서 ε 0이 가장 좋고, 무작위로 움직이는 ε는 학습 중 점수를 깎는 대가가 됩니다.

**만약 B — 출발 두 걸음 옆 (1, 1, 0)에 작은 꿀 +0.2(도착하면 끝)**. 큰 꿀의 값(약 0.30)이 작은 꿀(약 0.18)보다 크지만, 작은 꿀을 먼저 맛본 초파리는 거기에 머뭅니다.

| 초파리 | Q 시작값 | ε | 학습 뒤 큰 꿀에 가는 비율 | 큰 꿀을 처음 찾은 회차(시드 0~4) |
|---|---|---|---|---|
| 보통 | 0 | 0 | **0%** | 못 찾음 |
| 보통 | 0 | 0.1 | 0% | 못 찾음 |
| 보통 | 0 | 0.5 | 0% | 못 찾음 |
| 호기심 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (평균 88.4) |

무작위 움직임(ε)만으로는 거미줄 구멍 너머까지 닿지 못했고, "모르는 곳엔 좋은 게 있을 거야"라고 기대를 높게 시작한 초파리(낙관적 초깃값)만 큰 꿀을 찾았습니다.

## 핵심 숫자

| 핵심 숫자 | 화면 값 | 재현 코드 원래 값 |
|---|---|---|
| 걸음 수 · 무작위 → 학습 뒤 (최단 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| 성공률 90%를 넘긴 학습 회차 | **259회** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 만약 B · 큰 꿀에 가는 비율, 보통 → 호기심 초파리 | **0% → 100%** | 0.0 → 1.0 |

그 밖: 꿀을 처음 맛본 회차 108 · 137 · 142 · 125 · 138 → 평균 130 · 학습 뒤 자리 값 V 출발 0.302 · 거미줄 구멍 0.596

## 파트 (0번 만화 + 10개, 대사 41개 + 만화 4)

| # | 파트 | 장면 |
|---|---|---|
| 0 | 만화로 보는 상황 | 만화 4장(박사가 꿀을 숨김 → 거미줄에 걸린 초파리 → 빈 주판 → 좌표 격자) |
| 1 | 인트로: 정답 대신 꿀 | **3D** 처음 비행(회색, 거미줄) → 학습 뒤 비행(금색, 18걸음) |
| 2 | 상태 공간과 보상 | **3D** 세 축 = 위치, 행동 6방향, 보상, Q표 2,058개 |
| 3 | 에피소드와 누적 보상 | **3D** 무작위 비행 다섯 번 + 할인율 γ 곡선 |
| 4 | 가치 V: 색 구름 | **3D** 343곳을 자리 값으로 칠한 구름 |
| 5 | Q-러닝: 화살표 밭 | **3D** 학습 0~600회 스냅숏의 최선 행동 화살표 |
| 6 | 탐험: 두 가지 만약 | 만약 A ε 막대 + **3D** 만약 B 작은 꿀에 머문 자취 vs 호기심 초파리 |
| 7 | 잘 배웠나? | 걸음 수·꿀 도착 비율 학습 곡선 |
| 8 | 연표 | 벨만 1957 · 서튼 1988 · 왓킨스 1989 · 왓킨스·다얀 1992 · 서튼·바르토 1998 |
| 9 | 코드와 결과 | 결과 표, 줄마다 코드 강조 |
| 10 | 정리와 대가 | 처음 vs 학습 뒤 나란히, 대가, 클리어 이벤트 |

## 다시 만들기

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

표지·만화 4장·만약 카드 3장·썸네일은 Genspark 16비트 픽셀아트 그림입니다(2026-11-29, 지시문 `docs/genspark_prompts.md`, 캐릭터 정본 `docs/refs/`). `cover.py`는 그림이 있으면 덮어쓰지 않습니다.

## 폴더

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 출처

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 그림: 캐릭터 팩 fruitfly-lab-expressions.

---
글 · 안상선 ((주)M-Robo 대표) · CC BY-NC 4.0

---

<a id="en"></a>

# Assistant Haru's 3D Lab · EP.10 — A drop of honey instead of answers

> Supervised learning (EP.07, with answers) → unsupervised learning (EP.09, no answers) → **reinforcement learning (rewards instead of answers)**. A fruit fly flies through a grid space with three axes X1, X2, and X3, and learns the route to honey from rewards alone, even though no one tells it the answer.

- Page: `index.html` (GitHub Pages, one file) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html
- Cast: Assistant Haru · the Fruit Fly Researcher (agent, learns by trial and error from flying itself) · AbaBot (keeps the Q-table records) · the Doctor (comic, the quizmaster who hid the honey) · the unreleased family X1·X2·X3 (silhouettes), the owners of the three axes
- Question: **Can it learn the path from rewards alone, with no answers?**

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first visit the Korean page and your browser language is supported, it moves you to that language edition. If you open a translated URL, it opens as is.
- Add `?lang=en` or similar to the end of the address to open that language directly.
- Language edition files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Experiment world

| Item | Value |
|---|---|
| Space | 343 grid points in a 7 × 7 × 7 grid. X1 = x, X2 = y (height), X3 = z |
| Start · honey | (0, 0, 0) → (6, 6, 6), shortest 18 steps |
| Actions | ±1 along x, y, z (6 actions); bumping into a wall keeps it in place |
| Rewards | Honey +1 (end) · spider web −1 (end) · each step −0.01 |
| Spider web | The whole plane x = 3, with a single hole (3, 5, 1) |
| Learning | Tabular Q-learning, α 0.5 · γ 0.95, 600 episodes, seeds 0–4 |

## First run results (average of 5 seeds, `tools/experiment.py`)

| What | Value |
|---|---|
| Random flight | Ends in 35.9 steps on average; honey arrival 0% out of 200 flights; caught in the web 100% |
| Q-learning after learning (ε 0) | Averages **18.0 steps** (same as the shortest), success **100%** |
| The episode where the 20-episode success rate first passed 90% | 230 · 290 · 278 · 261 · 237 → average **259.2 episodes** |
| Average cumulative reward per ε over the last 100 episodes of learning | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Two "what-ifs" (part 6, "Exploration")

**What-if A — a world with only one honey** (table above). Starting Q at 0 with −0.01 per step makes unexplored paths (0) look better than paths already taken, so the fruit fly wanders on its own. That's why ε 0 works best, and random movement with a larger ε becomes a cost that lowers the score during learning.

**What-if B — a small honey +0.2 two steps beside the start at (1, 1, 0)** (reaching it ends the episode). The big honey's value (about 0.30) is larger than the small one's (about 0.18), but a fruit fly that tasted the small honey first stays there.

| Fruit Fly | Starting Q value | ε | Rate of going to the big honey after learning | Episode of first finding the big honey (seeds 0–4) |
|---|---|---|---|---|
| Ordinary | 0 | 0 | **0%** | Never found |
| Ordinary | 0 | 0.1 | 0% | Never found |
| Ordinary | 0 | 0.5 | 0% | Never found |
| Curious | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (average 88.4) |

Random movement (ε) alone never reached past the spider web hole; only the fruit fly that started with high hopes that "something good must be in unknown places" (optimistic initial values) found the big honey.

## Key numbers

| Key numbers | On screen | Original value from the reproduction code |
|---|---|---|
| Steps · random → after learning (shortest 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Learning episode where the success rate passed 90% | **259 episodes** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| What-if B · rate of going to big honey, ordinary → curious fruit fly | **0% → 100%** | 0.0 → 1.0 |

Others: episodes of first tasting the honey 108 · 137 · 142 · 125 · 138 → average 130 · value V after learning: start 0.302 · hole 0.596

## Parts (comic 0 + 10 more; 41 lines of dialogue + 4 comic panels)

| # | Part | Scene |
|---|---|---|
| 0 | The situation in comic form | Four comic panels (the Doctor hides the honey → the fruit fly caught in the web → a blank abacus → the coordinate grid) |
| 1 | Intro: honey instead of answers | **3D** First flight (gray, web) → flight after learning (gold, 18 steps) |
| 2 | State space and rewards | **3D** Three axes = position, six action directions, reward, 2,058 Q-table entries |
| 3 | Episodes and cumulative reward | **3D** Five random flights + discount factor γ curve |
| 4 | Value V: the color cloud | **3D** A cloud coloring the 343 positions by their values |
| 5 | Q-learning: the arrow field | **3D** Arrows of the best action across snapshots at 0–600 episodes |
| 6 | Exploration: two what-ifs | What-if A ε bars + **3D** trails of what-if B: stayed at the small honey vs curious fruit fly |
| 7 | Did it learn well? | Learning curves of step count and honey arrival rate |
| 8 | Timeline | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins & Dayan 1992 · Sutton & Barto 1998 |
| 9 | Code and results | Results table, with code highlighted per line |
| 10 | Summary and the price | First vs after learning side by side, the prices, clear event |

## Rebuilding

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

The cover, the 4 comic panels, the 3 what-if cards, and the thumbnail are 16-bit pixel art generated with Genspark (2026-11-29, prompts in `docs/genspark_prompts.md`, character reference in `docs/refs/`). `cover.py` does not overwrite existing images.

## Folder

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Sources

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Art: character pack fruitfly-lab-expressions.

---
Text · Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 助手小白的 3D 实验室 · EP.10 — 不给答案，只给一滴蜂蜜

> 监督学习（EP.07，有答案）→ 无监督学习（EP.09，无答案）→ **强化学习（用奖励代替答案）**。果蝇在 X1·X2·X3 三个轴的网格空间中飞行，即使没有人告诉答案，也只凭奖励学会去蜂蜜的路。

- 页面：`index.html`（GitHub Pages，单一文件）→ https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html
- 角色：助手小白 · 果蝇研究员（智能体，亲自飞行并试错）· 算盘宝（记录 Q 表）· 博士（漫画，藏蜂蜜的出题者）· 未公开的 X1·X2·X3（剪影）是三个轴的主人
- 问题：**即使只收到奖励而没有答案，也能学会路线吗？**

## 语言

本系列可以用韩语原版与 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址访问则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 实验世界

| 项目 | 数值 |
|---|---|
| 空间 | 7 × 7 × 7 格点 343 处。X1 = x，X2 = y（高度），X3 = z |
| 出发 · 蜂蜜 | (0, 0, 0) → (6, 6, 6)，最短 18 步 |
| 动作 | 沿 x·y·z 方向 ±1（6 种），撞墙则原地不动 |
| 奖励 | 蜂蜜 +1（结束）· 蛛网 −1（结束）· 每步 −0.01 |
| 蛛网 | 整个 x = 3 平面，只有一个孔洞 (3, 5, 1) |
| 学习 | 表格式 Q 学习，α 0.5 · γ 0.95，600 次，种子 0~4 |

## 首次运行结果（五个种子平均，`tools/experiment.py`）

| 项目 | 数值 |
|---|---|
| 随机飞行 | 平均 35.9 步结束，200 次中蜂蜜到达 0%，被蛛网粘住 100% |
| Q 学习后（ε 0） | 平均 **18.0 步**（与最短相同），成功率 **100%** |
| 最近 20 次成功率首次超过 90% 的回合 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2 次** |
| 各 ε 的最后 100 次平均累计奖励（学习中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 两个“如果”（第 6 段“探索”）

**如果 A — 只有一个蜂蜜的世界**（见上表）。Q 从 0 开始时，每步 −0.01，未去过的路（0）看起来比去过的路更好，因此果蝇会自然地四处探索。所以 ε 为 0 最好，随机移动的 ε 则成为学习中扣分的代价。

**如果 B — 在出发点两步远的 (1, 1, 0) 处放一个小蜂蜜 +0.2（到达即结束）**。大蜂蜜的价值（约 0.30）大于小蜂蜜（约 0.18），但先尝到小蜂蜜的果蝇会停在那里。

| 果蝇 | Q 初始值 | ε | 学习后前往大蜂蜜的比例 | 首次找到大蜂蜜的回合（种子 0~4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 未找到 |
| 普通 | 0 | 0.1 | 0% | 未找到 |
| 普通 | 0 | 0.5 | 0% | 未找到 |
| 好奇 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均 88.4） |

仅靠随机移动（ε）无法越过蛛网孔洞，只有“未知之处应该有好东西”而高估初始值（乐观初始化）的果蝇找到了大蜂蜜。

## 核心数字

| 核心数字 | 页面显示值 | 复现代码原始值 |
|---|---|---|
| 步数 · 随机 → 学习后（最短 18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率超过 90% 的学习回合 | **259 次** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 如果 B · 前往大蜂蜜的比例，普通 → 好奇的果蝇 | **0% → 100%** | 0.0 → 1.0 |

其他：首次尝到蜂蜜的回合 108 · 137 · 142 · 125 · 138 → 平均 130 · 学习后位置价值 V 出发 0.302 · 蛛网孔洞 0.596

## 段落（第 0 段漫画 + 10 段，台词 41 句 + 漫画 4 格）

| # | 段落 | 场景 |
|---|---|---|
| 0 | 漫画中的情况 | 漫画 4 格（博士藏蜂蜜 → 果蝇被蛛网粘住 → 空算盘 → 坐标网格） |
| 1 | 开场：不给答案，只给蜂蜜 | **3D** 最初的飞行（灰色，蛛网）→ 学习后的飞行（金色，18 步） |
| 2 | 状态空间与奖励 | **3D** 三个轴 = 位置，行动6个方向，奖励，Q表2,058个 |
| 3 | 回合与累计奖励 | **3D** 随机飞行五次 + 折扣率 γ 曲线 |
| 4 | 价值 V：彩色云 | **3D** 用位置价值为 343 处着色的云 |
| 5 | Q 学习：箭头田 | **3D** 学习 0~600 次快照中的最优动作箭头 |
| 6 | 探索：两个“如果” | 如果 A 的 ε 柱状图 + **3D** 如果 B 停留在小蜂蜜的轨迹 vs 好奇的果蝇 |
| 7 | 学得好吗？ | 步数与蜂蜜到达率学习曲线 |
| 8 | 年表 | 贝尔曼 1957 · 萨顿 1988 · 沃特金斯 1989 · 沃特金斯·达扬 1992 · 萨顿·巴托 1998 |
| 9 | 代码与结果 | 结果表，每行高亮对应代码 |
| 10 | 总结与代价 | 最初与学习后并列，代价，通关事件 |

## 重新制作

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

封面、漫画 4 格、如果卡片 3 张与缩略图为 Genspark 16 位像素画（2026-11-29，提示词 `docs/genspark_prompts.md`，角色原版 `docs/refs/`）。`cover.py` 在已有图片时不会覆盖。

## 文件夹

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出处

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 图：角色包 fruitfly-lab-expressions。

---
文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 · EP.10 — 正解の代わりにハチミツひと滴

> 教師あり学習（EP.07、正解あり）→ 教師なし学習（EP.09、正解なし）→ **強化学習（正解の代わりに報酬）**。ショウジョウバエがX1・X2・X3の3軸の格子空間を飛び、誰も正解を教えなくても、報酬だけでハチミツへの道を学びます。

- ページ：`index.html`（GitHub Pages、1ファイル） → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html
- 登場人物：助手ハル · ショウジョウバエ研究員（エージェント、自ら飛んで試行錯誤） · アバボット（Q表の記録係） · 博士（マンガ、ハチミツを隠した出題者） · 未公開の仲間X1・X2・X3（シルエット）は3軸の持ち主
- 問い：**正解がなく報酬だけを受け取っても、道を学べるだろうか？**

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 実験の世界

| 項目 | 値 |
|---|---|
| 空間 | 7 × 7 × 7の格子点343か所。X1 = x、X2 = y（高さ）、X3 = z |
| 出発 · ハチミツ | (0, 0, 0) → (6, 6, 6)、最短18歩 |
| 行動 | x・y・zの方向に±1（6種類）、壁にぶつかればその場にとどまる |
| 報酬 | ハチミツ +1（終わり）· クモの巣 −1（終わり）· 1歩 −0.01 |
| クモの巣 | x = 3の面全体、穴ひとつ (3, 5, 1) |
| 学習 | 表形式Q学習、α 0.5 · γ 0.95、600回、シード0〜4 |

## 最初の実行結果（5シードの平均、`tools/experiment.py`）

| 何 | 値 |
|---|---|
| ランダムな飛行 | 平均35.9歩で終わり、200回中ハチミツ到達0%、クモの巣に引っかかる100% |
| Q学習後（ε 0） | 平均 **18.0歩**（最短と同じ）、成功 **100%** |
| 直近20回の成功率が初めて90%を超えた回 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2回** |
| εごとの最後100回の平均累積報酬（学習中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 2つの「もし」（6番目のパート「探索」）

**「もし」A — ハチミツがひとつだけの世界**（上の表）。Qを0から開始すると、1歩ごとに−0.01のため、まだ行っていない道（0）が行った道より良く見え、ショウジョウバエは自然と動き回ります。そのため ε 0が最も良く、でたらめに動くεは学習中に点数を下げる代償になります。

**「もし」B — 出発から2歩の横 (1, 1, 0) に小さなハチミツ +0.2（着いたら終わり）**。大きなハチミツの値（約0.30）は小さなハチミツ（約0.18）より大きいのですが、小さなハチミツを先に味わったショウジョウバエはそこに留まってしまいます。

| ショウジョウバエ | Qの初期値 | ε | 学習後に大きなハチミツへ行く割合 | 大きなハチミツを初めて見つけた回（シード0〜4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 見つからず |
| 普通 | 0 | 0.1 | 0% | 見つからず |
| 普通 | 0 | 0.5 | 0% | 見つからず |
| 好奇心 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均88.4） |

でたらめな動き（ε）だけでは、クモの巣の穴の向こうまで届きませんでした。「分からない場所には良いものがあるはず」と期待を高く始めたショウジョウバエ（楽観的初期値）だけが、大きなハチミツを見つけました。

## 要の数字

| 要の数字 | 画面の値 | 再現コードの元の値 |
|---|---|---|
| 歩数 · ランダム → 学習後（最短18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率90%を超えた学習の回 | **259回** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 「もし」B · 大きなハチミツへ行く割合、普通 → 好奇心のあるショウジョウバエ | **0% → 100%** | 0.0 → 1.0 |

その他：ハチミツを初めて味わった回 108 · 137 · 142 · 125 · 138 → 平均130 · 学習後の場所の価値V 出発 0.302 · クモの巣の穴 0.596

## パート（0番のマンガ + 10個、セリフ41個 + マンガ4）

| # | パート | 場面 |
|---|---|---|
| 0 | マンガで見る状況 | マンガ4コマ（博士がハチミツを隠す → クモの巣に引っかかるショウジョウバエ → 空のそろばん → 座標格子） |
| 1 | 導入：正解の代わりにハチミツ | **3D** 最初の飛行（灰色、クモの巣）→ 学習後の飛行（金色、18歩） |
| 2 | 状態空間と報酬 | **3D** 3軸 = 位置、行動6方向、報酬、Q表2,058個 |
| 3 | エピソードと累積報酬 | **3D** ランダムな飛行5回 + 割引率γの曲線 |
| 4 | 価値V：色の雲 | **3D** 343か所を価値で塗った雲 |
| 5 | Q学習：矢印の畑 | **3D** 学習0〜600回のスナップショットの最善行動の矢印 |
| 6 | 探索：2つの「もし」 | 「もし」Aのεの棒 + **3D** 「もし」B 小さなハチミツにとどまった軌跡 vs 好奇心のあるショウジョウバエ |
| 7 | ちゃんと学べたかな？ | 歩数・ハチミツ到達割合の学習曲線 |
| 8 | 年表 | ベルマン1957 · サットン1988 · ワトキンス1989 · ワトキンス・ダヤン1992 · サットン・バルトー1998 |
| 9 | コードと結果 | 結果表、行ごとにコードを強調 |
| 10 | まとめと代償 | 最初 と 学習後 を並べる、代償、クリアのイベント |

## 作り直す

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

表紙・マンガ4コマ・「もし」カード3枚・サムネイルはGenspark 16ビットのピクセルアートです（2026-11-29、指示文 `docs/genspark_prompts.md`、キャラクターの正本 `docs/refs/`）。`cover.py` は絵があれば上書きしません。

## フォルダ

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出典

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 絵：キャラクターパック fruitfly-lab-expressions.

---
文 · 安相善（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi · EP.10 — shakar oʻrniga asal tomchisi

> Nazoratli oʻrganish (EP.07, javob bor) → nazoratsiz oʻrganish (EP.09, javob yoʻq) → **mustahkamlovchi oʻrganish (javob oʻrniga mukofot)**. Ari X1·X2·X3 uch oʻqli panjara fazosida uchadi va hech kim javobni aytmasa ham faqat mukofotlar bilan asal yoʻlini oʻrganadi.

- Sahifa: `index.html` (GitHub Pages, bitta fayl) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html
- Ishtirokchilar: yordamchi Haru · ari tadqiqotchisi (agent, oʻzi uchib xato-tuzatish orqali oʻrganadi) · AbaBot (Q-jadval yozuvchisi) · doktor (komiks, asalni yashirgan tuzuvchi) · hali ochilmagan X1·X2·X3 (siluet) — uch oʻqning egalari
- Savol: **Javobsiz, faqat mukofot bilan ham yoʻlni oʻrganish mumkinmi?**

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki oʻng pastki 🌐 bannerdan tanlanadi. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tajriba dunyosi

| Element | Qiymat |
|---|---|
| Fazo | 7 × 7 × 7 panjara nuqtasi, 343 joy. X1 = x, X2 = y (balandlik), X3 = z |
| Boshlanish · asal | (0, 0, 0) → (6, 6, 6), eng qisqa 18 qadam |
| Harakat | x·y·z boʻylab ±1 (6 xil), devorga urilsa joyida qoladi |
| Mukofot | Asal +1 (tugash) · oʻrgimchak toʻri −1 (tugash) · bir qadam −0.01 |
| Oʻrgimchak toʻri | Butun x = 3 tekisligi, bitta teshik (3, 5, 1) |
| Oʻrganish | Jadval usulidagi Q-oʻrganish, α 0.5 · γ 0.95, 600 marta, urugʻ 0–4 |

## Birinchi ishga tushirish natijasi (besh urugʻ oʻrtachasi, `tools/experiment.py`)

| Nima | Qiymat |
|---|---|
| Tasodifiy uchish | Oʻrtacha 35.9 qadamda tugaydi, 200 tadan asal 0%, oʻrgimchak toʻriga ilinish 100% |
| Q-oʻrganishdan keyin (ε 0) | Oʻrtacha **18.0 qadam** (eng qisqa bilan teng), muvaffaqiyat **100%** |
| Oxirgi 20 uchishdagi muvaffaqiyat birinchi marta 90% dan oshgan uchish | 230 · 290 · 278 · 261 · 237 → oʻrtacha **259.2 marta** |
| ε boʻyicha oxirgi 100 ta oʻrtacha yigʻilgan mukofot (oʻrganish davomida) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Ikki «agar» (6-qism «tadqiqot»)

**Agar A — faqat bitta asal boʻlgan dunyo** (yuqoridagi jadval). Q ni 0 dan boshlasak, har qadamda −0.01 boʻlgani uchun hali bormagan yoʻl (0) bordan yaxshi koʻrinib, ari oʻzi aylanadi. Shuning uchun ε 0 eng yaxshi, tasodifiy harakat qilgan ε esa oʻrganish davomida ballni kamaytiradi.

**Agar B — boshlanishdan ikki qadam narida (1, 1, 0) kichik asal +0.2 (yetganda tugaydi)**. Katta asalning qiymati (taxminan 0.30) kichik asalnikidan (taxminan 0.18) katta, ammo kichik asalni birinchi tatigan ari oʻsha yerda qolib ketadi.

| Pashsha | Q boshlangʻich qiymati | ε | Oʻrganishdan keyin katta asalga borish ulushi | Katta asalni birinchi topgan uchish (urugʻ 0–4) |
|---|---|---|---|---|
| Oddiy | 0 | 0 | **0%** | Topilmadi |
| Oddiy | 0 | 0.1 | 0% | Topilmadi |
| Oddiy | 0 | 0.5 | 0% | Topilmadi |
| Qiziquvchan | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (oʻrtacha 88.4) |

Faqat tasodifiy harakat (ε) bilan oʻrgimchak toʻri teshigidan narigi tomonga yetib boʻlmadi. «Noma'lum joyda yaxshi narsa bor» deb boshlangʻich qiymatni yuqori qoʻygan ari (optimistik boshlangʻich qiymat) faqat katta asalni topdi.

## Asosiy raqamlar

| Asosiy raqamlar | Ekrandagi qiymat | Takrorlash kodidagi asl qiymat |
|---|---|---|
| Qadamlar soni · tasodifiy → oʻrganishdan keyin (eng qisqa 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| 90% dan oshgan oʻrganish uchishi | **259 marta** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Agar B · katta asalga borish ulushi, oddiy → qiziquvchan ari | **0% → 100%** | 0.0 → 1.0 |

Boshqa: asalni birinchi tatgan uchish 108 · 137 · 142 · 125 · 138 → oʻrtacha 130 · oʻrganishdan keyingi joy qiymati V: boshlanish 0.302 · oʻrgimchak toʻri teshigi 0.596

## Qismlar (0-komiks + 10 ta, replika 41 ta + komiks 4)

| # | Qism | Sahna |
|---|---|---|
| 0 | Komikslarda vaziyat | 4 komiks kadr (doktor asalni yashiradi → oʻrgimchak toʻriga ilingan ari → boʻsh hisobchot → koordinata panjarasi) |
| 1 | Kirish: javobsiz, asal bilan | **3D** Birinchi uchish (kulrang, oʻrgimchak toʻri) → oʻrganishdan keyingi uchish (oltin, 18 qadam) |
| 2 | Holat fazosi va mukofot | **3D** Uchta oʻq = joy, 6 ta harakat yoʻnalishi, mukofot, 2 058 ta Q-jadval raqami |
| 3 | Epizod va yigʻilgan mukofot | **3D** Beshta tasodifiy uchish + chegirma koeffitsienti γ egri chizigʻi |
| 4 | Qiymat V: rangli bulut | **3D** 343 joyni qiymat boʻyicha boʻyagan bulut |
| 5 | Q-oʻrganish: oʻqli dala | **3D** 0–600 marta oʻrganish suratlaridagi eng yaxshi harakat oʻqlari |
| 6 | Tadqiqot: ikki «agar» | Agar A ε ustunlari + **3D** agar B kichik asalda qolgan iz va qiziquvchan ari |
| 7 | Yaxshi oʻrgandimmi? | Qadamlar va asalga yetish ulushi egri chizigʻi |
| 8 | Xronologiya | Bellman 1957 · Sutton 1988 · Vatkins 1989 · Vatkins–Dayan 1992 · Sutton–Barto 1998 |
| 9 | Kod va natija | Natijalar jadvali, har qator kodi ajratib koʻrsatilgan |
| 10 | Xulosa va narx | Birinchi va oʻrganishdan keyingi uchish yonma-yon, narx, yakuniy hodisa |

## Qayta yaratish

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Muqova, 4 komiks kadr, 3 «agar» kartasi va miniatyura — Genspark 16-bit piksel rasmi (2026-11-29, buyruq `docs/genspark_prompts.md`, belgi asl nusxalari `docs/refs/`). `cover.py` rasm bor boʻlsa uni qayta yozmaydi.

## Papka

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Manba

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Rasmlar: belgilar toʻplami fruitfly-lab-expressions.

---
Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория ассистента Ха-ру · EP.10 — не эталон, а капля мёда

> Обучение с учителем (EP.07, есть ответы) → обучение без учителя (EP.09, ответов нет) → **обучение с подкреплением (вместо ответа — награда)**. Дрозофила летает по решётке трёх осей X1·X2·X3, и даже без подсказок ответов учится находить мёд только по наградам.

- Страница: `index.html` (GitHub Pages, один файл) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html
- Действующие лица: ассистент Ха-ру · дрозофила-исследователь (агент, учится методом проб и ошибок) · АбаБот (ведёт таблицу Q) · Доктор (комикс, спрятал мёд) · X1–X3 (ещё не открытые члены команды, хозяева трёх осей)
- Вопрос: **можно ли научиться находить путь, получая только награды, без правильных ответов?**

## Язык

Эта серия доступна на корейском оригинале и на шести других языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Если вы зашли по адресу перевода, страница открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` (или другой код).
- Файлы версий языков имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Экспериментальный мир

| Пункт | Значение |
|---|---|
| Пространство | Сетка 7 × 7 × 7 точек: 343 клетки. X1 = x, X2 = y (высота), X3 = z |
| Старт · мёд | (0, 0, 0) → (6, 6, 6), минимум 18 шагов |
| Действия | ±1 по осям x, y, z (6 вариантов), в стену — остаётся на месте |
| Награды | мёд +1 (конец) · паутина −1 (конец) · шаг −0.01 |
| Паутина | вся плоскость x = 3, одна дыра (3, 5, 1) |
| Обучение | Табличное Q-обучение, α 0.5 · γ 0.95, 600 эпизодов, сиды 0–4 |

## Первые результаты (среднее по 5 сидам, `tools/experiment.py`)

| Что | Значение |
|---|---|
| Полёт наугад | в среднем 35.9 шага до конца, из 200 полётов мёд 0%, паутина 100% |
| После обучения Q-обучения (ε 0) | в среднем **18.0 шагов** (как минимум), успех **100%** |
| Полёт, на котором успех за последние 20 полётов впервые превысил 90% | 230 · 290 · 278 · 261 · 237 → в среднем **259.2 полёта** |
| Средняя суммарная награда по ε за последние 100 полётов (при обучении) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Два «а что если» (часть 6 «Исследование»)

**Что если A — мир с одним мёдом** (таблица выше). Если Q стартует с 0, при шаге −0.01 непроверенный путь (0) кажется лучше пройденного, и дрозофила сама бродит. Поэтому ε 0 лучше всего, а случайные движения при ε — это потеря очков во время обучения.

**Что если B — маленький мёд +0.2 в двух шагах от старта (1, 1, 0), после него эпизод заканчивается**. Ценность большого мёда (около 0.30) выше маленького (около 0.18), но дрозофила, попробовавшая маленький мёд первой, остаётся рядом с ним.

| Дрозофила | Стартовое значение Q | ε | Доля движения к большому мёду после обучения | Полёт, на котором впервые найден большой мёд (сиды 0–4) |
|---|---|---|---|---|
| обычная | 0 | 0 | **0%** | не найден |
| обычная | 0 | 0.1 | 0% | не найден |
| обычная | 0 | 0.5 | 0% | не найден |
| любопытная | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (в среднем 88.4) |

Одних случайных движений (ε) не хватило, чтобы перелететь через дыру в паутине. Только дрозофила, которая начала с высоких ожиданий «в неизвестном есть что-то хорошее» (оптимистичная инициализация), нашла большой мёд.

## Ключевые числа

| Ключевые числа | Значение на экране | Исходное значение кода |
|---|---|---|
| Число шагов · наугад → после обучения (минимум 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Полёт обучения, на котором успех впервые превысил 90% | **259** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Что если B · доля движения к большому мёду, обычная → любопытная дрозофила | **0% → 100%** | 0.0 → 1.0 |

Прочее: полёты, на которых впервые найден мёд — 108 · 137 · 142 · 125 · 138 → в среднем 130 · ценность клетки V после обучения: старт 0.302 · клетка у дыры 0.596

## Части (часть 0 — комикс + 10 частей, 41 реплика + 4 кадра комикса)

| # | Часть | Сцена |
|---|---|---|
| 0 | Ситуация в комиксе | Комикс из 4 кадров (Доктор прячет мёд → дрозофила застряла в паутине → пустые счёты → координатная сетка) |
| 1 | Вступление: не эталон, а мёд | **3D** первый полёт (серый, паутина) → полёт после обучения (золотой, 18 шагов) |
| 2 | Пространство состояний и награды | **3D**: три оси = положение, шесть действий, награда, таблица Q из 2 058 чисел |
| 3 | Эпизоды и суммарная награда | **3D** пять полётов наугад + кривая коэффициента дисконтирования γ |
| 4 | Ценность V: облако цветов | **3D** 343 клетки, окрашенные ценностью |
| 5 | Q-обучение: поле стрелок | **3D** стрелки лучших действий на снимках обучения 0–600 полётов |
| 6 | Исследование: два «а что если» | Полоски ε для «что если A» + **3D** «что если B»: след застрявшей на маленьком мёде обычной дрозофилы и любопытной |
| 7 | Ты хорошо выучила? | Кривые обучения: число шагов и доля прилётов к мёду |
| 8 | Хронология | Беллман 1957 · Саттон 1988 · Уоткинс 1989 · Уоткинс и Даян 1992 · Саттон и Барто 1998 |
| 9 | Код и результаты | Таблица результатов, код подсвечен по строкам |
| 10 | Итоги и цена | Рядом первый полёт и полёт после обучения, цена, финишное событие |

## Как воссоздать

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Обложка, комикс из 4 кадров, 3 карточки «что если» и миниатюра — иллюстрации в 16-битном пиксель-арте от Genspark (2026-11-29, инструкции `docs/genspark_prompts.md`, эталон персонажей `docs/refs/`). `cover.py` не перезаписывает существующие изображения.

## Папка

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Источник

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Рисунки: набор персонажей fruitfly-lab-expressions.

---
Текст · Ан Сансун (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru · EP.10 — Không đáp án, chỉ một giọt mật ong

> Học có giám sát (EP.07, có đáp án) → Học không giám sát (EP.09, không đáp án) → **Học tăng cường (phần thưởng thay cho đáp án)**. Ruồi giấm bay trong không gian lưới ba trục X1·X2·X3, và dù không ai chỉ đáp án, nó vẫn học đường đến mật ong chỉ bằng phần thưởng.

- Trang: `index.html` (GitHub Pages, một tệp) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html
- Nhân vật: trợ lý Haru · ruồi giấm nghiên cứu viên (tác nhân, tự bay và thử sai) · AbaBot (ghi bảng Q) · Tiến sĩ (truyện tranh, người ra đề giấu mật ong) · các thành viên chưa công bố X1·X2·X3 (bóng) là chủ của ba trục
- Câu hỏi: **Chỉ nhận phần thưởng mà không có đáp án, có học được đường đi không?**

## Ngôn ngữ

Bộ này có bản gốc tiếng Hàn và sáu bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở ô 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Thế giới thí nghiệm

| Mục | Giá trị |
|---|---|
| Không gian | Lưới 7 × 7 × 7 gồm 343 điểm. X1 = x, X2 = y (độ cao), X3 = z |
| Xuất phát · mật ong | (0, 0, 0) → (6, 6, 6), ngắn nhất 18 bước |
| Hành động | ±1 theo hướng x·y·z (6 loại), đụng tường thì đứng yên |
| Phần thưởng | Mật ong +1 (kết thúc) · mạng nhện −1 (kết thúc) · mỗi bước −0.01 |
| Mạng nhện | Toàn bộ mặt phẳng x = 3, một lỗ duy nhất (3, 5, 1) |
| Học | Q-learning bảng, α 0.5 · γ 0.95, 600 lượt, seed 0~4 |

## Kết quả chạy đầu tiên (trung bình 5 seed, `tools/experiment.py`)

| Gì | Giá trị |
|---|---|
| Bay ngẫu nhiên | Trung bình 35.9 bước thì kết thúc, trong 200 lần mật ong đến 0%, vướng mạng nhện 100% |
| Sau học Q-learning (ε 0) | Trung bình **18.0 bước** (bằng mức ngắn nhất), thành công **100%** |
| Lần mà tỉ lệ thành công 20 lần gần nhất lần đầu vượt 90% | 230 · 290 · 278 · 261 · 237 → trung bình **259.2 lần** |
| Phần thưởng tích lũy trung bình 100 lần cuối theo ε (khi học) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Hai 'giả thiết' (phần 6 'Thăm dò')

**Giả thiết A — thế giới chỉ có một mật ong** (bảng trên). Khi bắt đầu Q từ 0, mỗi bước −0.01 nên đường chưa đi (0) trông tốt hơn đường đã đi, ruồi tự đi thăm dò. Vì vậy ε 0 tốt nhất, còn đi ngẫu nhiên theo ε là cái giá làm giảm điểm khi học.

**Giả thiết B — mật nhỏ +0.2 đặt cách xuất phát hai bước ở (1, 1, 0) (đến là kết thúc)**. Giá trị mật lớn (khoảng 0.30) lớn hơn mật nhỏ (khoảng 0.18), nhưng ruồi đã nếm mật nhỏ trước sẽ đứng lại đó.

| Ruồi giấm | Giá trị bắt đầu của Q | ε | Tỉ lệ đi đến mật lớn sau khi học | Lần đầu tìm thấy mật lớn (seed 0~4) |
|---|---|---|---|---|
| Thường | 0 | 0 | **0%** | Không tìm thấy |
| Thường | 0 | 0.1 | 0% | Không tìm thấy |
| Thường | 0 | 0.5 | 0% | Không tìm thấy |
| Tò mò | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (trung bình 88.4) |

Chỉ bằng di chuyển ngẫu nhiên (ε) thì không vượt được qua lỗ mạng nhện, chỉ có ruồi bắt đầu với kỳ vọng cao (khởi tạo lạc quan) "chỗ chưa biết chắc có thứ tốt" mới tìm được mật lớn.

## Con số cốt lõi

| Con số cốt lõi | Giá trị trên màn hình | Giá trị gốc của mã tái lập |
|---|---|---|
| Số bước · ngẫu nhiên → sau học (ngắn nhất 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Lần học mà tỉ lệ thành công vượt 90% | **259 lần** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Giả thiết B · tỉ lệ đi đến mật lớn, ruồi thường → ruồi tò mò | **0% → 100%** | 0.0 → 1.0 |

Khác: lần đầu nếm mật 108 · 137 · 142 · 125 · 138 → trung bình 130 · giá trị ô sau học V xuất phát 0.302 · lỗ mạng nhện 0.596

## Phần (truyện 0 + 10 phần, 41 câu thoại + truyện 4)

| # | Phần | Cảnh |
|---|---|---|
| 0 | Tình huống bằng truyện tranh | Truyện 4 khung (Tiến sĩ giấu mật → ruồi vướng mạng nhện → bảng tính trống → lưới tọa độ) |
| 1 | Mở đầu: không đáp án, chỉ mật ong | **3D** Lần bay đầu (xám, mạng nhện) → lần bay sau khi học (vàng, 18 bước) |
| 2 | Không gian trạng thái và phần thưởng | **3D** ba trục = vị trí, 6 hướng hành động, phần thưởng, bảng Q 2.058 ô |
| 3 | Tập và phần thưởng tích lũy | **3D** Năm lần bay ngẫu nhiên + đường cong chiết khấu γ |
| 4 | Giá trị V: đám mây màu | **3D** Đám mây tô 343 ô theo giá trị ô |
| 5 | Q-learning: bãi mũi tên | **3D** Mũi tên hành động tốt nhất ở ảnh chụp lần 0~600 |
| 6 | Thăm dò: hai giả thiết | Thanh ε giả thiết A + **3D** vệt ở mật nhỏ giả thiết B: ruồi thường so với ruồi tò mò |
| 7 | Đã học tốt chưa? | Đường cong học: số bước và tỉ lệ đến mật ong |
| 8 | Dòng thời gian | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins·Dayan 1992 · Sutton·Barto 1998 |
| 9 | Mã và kết quả | Bảng kết quả, làm sáng mã tương ứng từng dòng |
| 10 | Tổng kết và cái giá | Đặt cạnh nhau lần đầu và sau học, cái giá, sự kiện hoàn thành |

## Làm lại

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Bìa, truyện 4 khung, 3 thẻ giả thiết và ảnh thu nhỏ là tranh pixel 16-bit từ Genspark (2026-11-29, chỉ dẫn `docs/genspark_prompts.md`, bản chuẩn nhân vật `docs/refs/`). `cover.py` không ghi đè khi đã có tranh.

## Thư mục

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Nguồn

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Hình: bộ nhân vật fruitfly-lab-expressions.

---
Văn · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Assistant Haru's 3D Lab · EP.10 — A drop of honey instead of answers

> Supervised learning (EP.07, with answers) → unsupervised learning (EP.09, no answers) → **reinforcement learning (rewards instead of answers)**. A fruit fly flies through a grid space with three axes X1, X2, and X3, and learns the route to honey from rewards alone, even though no one tells it the answer.

- Page: `index.html` (GitHub Pages, one file) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html
- Cast: Assistant Haru · the Fruit Fly Researcher (agent, learns by trial and error from flying itself) · AbaBot (keeps the Q-table records) · the Doctor (comic, the quizmaster who hid the honey) · the unreleased family X1·X2·X3 (silhouettes), the owners of the three axes
- Question: **Can it learn the path from rewards alone, with no answers?**

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first visit the Korean page and your browser language is supported, it moves you to that language edition. If you open a translated URL, it opens as is.
- Add `?lang=en` or similar to the end of the address to open that language directly.
- Language edition files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Experiment world

| Item | Value |
|---|---|
| Space | 343 grid points in a 7 × 7 × 7 grid. X1 = x, X2 = y (height), X3 = z |
| Start · honey | (0, 0, 0) → (6, 6, 6), shortest 18 steps |
| Actions | ±1 along x, y, z (6 actions); bumping into a wall keeps it in place |
| Rewards | Honey +1 (end) · spider web −1 (end) · each step −0.01 |
| Spider web | The whole plane x = 3, with a single hole (3, 5, 1) |
| Learning | Tabular Q-learning, α 0.5 · γ 0.95, 600 episodes, seeds 0–4 |

## First run results (average of 5 seeds, `tools/experiment.py`)

| What | Value |
|---|---|
| Random flight | Ends in 35.9 steps on average; honey arrival 0% out of 200 flights; caught in the web 100% |
| Q-learning after learning (ε 0) | Averages **18.0 steps** (same as the shortest), success **100%** |
| The episode where the 20-episode success rate first passed 90% | 230 · 290 · 278 · 261 · 237 → average **259.2 episodes** |
| Average cumulative reward per ε over the last 100 episodes of learning | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Two "what-ifs" (part 6, "Exploration")

**What-if A — a world with only one honey** (table above). Starting Q at 0 with −0.01 per step makes unexplored paths (0) look better than paths already taken, so the fruit fly wanders on its own. That's why ε 0 works best, and random movement with a larger ε becomes a cost that lowers the score during learning.

**What-if B — a small honey +0.2 two steps beside the start at (1, 1, 0)** (reaching it ends the episode). The big honey's value (about 0.30) is larger than the small one's (about 0.18), but a fruit fly that tasted the small honey first stays there.

| Fruit Fly | Starting Q value | ε | Rate of going to the big honey after learning | Episode of first finding the big honey (seeds 0–4) |
|---|---|---|---|---|
| Ordinary | 0 | 0 | **0%** | Never found |
| Ordinary | 0 | 0.1 | 0% | Never found |
| Ordinary | 0 | 0.5 | 0% | Never found |
| Curious | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (average 88.4) |

Random movement (ε) alone never reached past the spider web hole; only the fruit fly that started with high hopes that "something good must be in unknown places" (optimistic initial values) found the big honey.

## Key numbers

| Key numbers | On screen | Original value from the reproduction code |
|---|---|---|
| Steps · random → after learning (shortest 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Learning episode where the success rate passed 90% | **259 episodes** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| What-if B · rate of going to big honey, ordinary → curious fruit fly | **0% → 100%** | 0.0 → 1.0 |

Others: episodes of first tasting the honey 108 · 137 · 142 · 125 · 138 → average 130 · value V after learning: start 0.302 · hole 0.596

## Parts (comic 0 + 10 more; 41 lines of dialogue + 4 comic panels)

| # | Part | Scene |
|---|---|---|
| 0 | The situation in comic form | Four comic panels (the Doctor hides the honey → the fruit fly caught in the web → a blank abacus → the coordinate grid) |
| 1 | Intro: honey instead of answers | **3D** First flight (gray, web) → flight after learning (gold, 18 steps) |
| 2 | State space and rewards | **3D** Three axes = position, six action directions, reward, 2,058 Q-table entries |
| 3 | Episodes and cumulative reward | **3D** Five random flights + discount factor γ curve |
| 4 | Value V: the color cloud | **3D** A cloud coloring the 343 positions by their values |
| 5 | Q-learning: the arrow field | **3D** Arrows of the best action across snapshots at 0–600 episodes |
| 6 | Exploration: two what-ifs | What-if A ε bars + **3D** trails of what-if B: stayed at the small honey vs curious fruit fly |
| 7 | Did it learn well? | Learning curves of step count and honey arrival rate |
| 8 | Timeline | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins & Dayan 1992 · Sutton & Barto 1998 |
| 9 | Code and results | Results table, with code highlighted per line |
| 10 | Summary and the price | First vs after learning side by side, the prices, clear event |

## Rebuilding

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

The cover, the 4 comic panels, the 3 what-if cards, and the thumbnail are 16-bit pixel art generated with Genspark (2026-11-29, prompts in `docs/genspark_prompts.md`, character reference in `docs/refs/`). `cover.py` does not overwrite existing images.

## Folder

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Sources

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Art: character pack fruitfly-lab-expressions.

---
Text · Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="en"></a>

# Assistant Haru's 3D Lab · EP.10 — A drop of honey instead of answers

> Supervised learning (EP.07, with answers) → unsupervised learning (EP.09, no answers) → **reinforcement learning (rewards instead of answers)**. A fruit fly flies through a grid space with three axes X1, X2, and X3, and learns the route to honey from rewards alone, even though no one tells it the answer.

- Page: `index.html` (GitHub Pages, one file) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html
- Cast: Assistant Haru · the Fruit Fly Researcher (agent, learns by trial and error from flying itself) · AbaBot (keeps the Q-table records) · the Doctor (comic, the quizmaster who hid the honey) · the unreleased family X1·X2·X3 (silhouettes), the owners of the three axes
- Question: **Can it learn the path from rewards alone, with no answers?**

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first visit the Korean page and your browser language is supported, it moves you to that language edition. If you open a translated URL, it opens as is.
- Add `?lang=en` or similar to the end of the address to open that language directly.
- Language edition files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Experiment world

| Item | Value |
|---|---|
| Space | 343 grid points in a 7 × 7 × 7 grid. X1 = x, X2 = y (height), X3 = z |
| Start · honey | (0, 0, 0) → (6, 6, 6), shortest 18 steps |
| Actions | ±1 along x, y, z (6 actions); bumping into a wall keeps it in place |
| Rewards | Honey +1 (end) · spider web −1 (end) · each step −0.01 |
| Spider web | The whole plane x = 3, with a single hole (3, 5, 1) |
| Learning | Tabular Q-learning, α 0.5 · γ 0.95, 600 episodes, seeds 0–4 |

## First run results (average of 5 seeds, `tools/experiment.py`)

| What | Value |
|---|---|
| Random flight | Ends in 35.9 steps on average; honey arrival 0% out of 200 flights; caught in the web 100% |
| Q-learning after learning (ε 0) | Averages **18.0 steps** (same as the shortest), success **100%** |
| The episode where the 20-episode success rate first passed 90% | 230 · 290 · 278 · 261 · 237 → average **259.2 episodes** |
| Average cumulative reward per ε over the last 100 episodes of learning | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Two "what-ifs" (part 6, "Exploration")

**What-if A — a world with only one honey** (table above). Starting Q at 0 with −0.01 per step makes unexplored paths (0) look better than paths already taken, so the fruit fly wanders on its own. That's why ε 0 works best, and random movement with a larger ε becomes a cost that lowers the score during learning.

**What-if B — a small honey +0.2 two steps beside the start at (1, 1, 0)** (reaching it ends the episode). The big honey's value (about 0.30) is larger than the small one's (about 0.18), but a fruit fly that tasted the small honey first stays there.

| Fruit Fly | Starting Q value | ε | Rate of going to the big honey after learning | Episode of first finding the big honey (seeds 0–4) |
|---|---|---|---|---|
| Ordinary | 0 | 0 | **0%** | Never found |
| Ordinary | 0 | 0.1 | 0% | Never found |
| Ordinary | 0 | 0.5 | 0% | Never found |
| Curious | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (average 88.4) |

Random movement (ε) alone never reached past the spider web hole; only the fruit fly that started with high hopes that "something good must be in unknown places" (optimistic initial values) found the big honey.

## Key numbers

| Key numbers | On screen | Original value from the reproduction code |
|---|---|---|
| Steps · random → after learning (shortest 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Learning episode where the success rate passed 90% | **259 episodes** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| What-if B · rate of going to big honey, ordinary → curious fruit fly | **0% → 100%** | 0.0 → 1.0 |

Others: episodes of first tasting the honey 108 · 137 · 142 · 125 · 138 → average 130 · value V after learning: start 0.302 · hole 0.596

## Parts (comic 0 + 10 more; 41 lines of dialogue + 4 comic panels)

| # | Part | Scene |
|---|---|---|
| 0 | The situation in comic form | Four comic panels (the Doctor hides the honey → the fruit fly caught in the web → a blank abacus → the coordinate grid) |
| 1 | Intro: honey instead of answers | **3D** First flight (gray, web) → flight after learning (gold, 18 steps) |
| 2 | State space and rewards | **3D** Three axes = position, six action directions, reward, 2,058 Q-table entries |
| 3 | Episodes and cumulative reward | **3D** Five random flights + discount factor γ curve |
| 4 | Value V: the color cloud | **3D** A cloud coloring the 343 positions by their values |
| 5 | Q-learning: the arrow field | **3D** Arrows of the best action across snapshots at 0–600 episodes |
| 6 | Exploration: two what-ifs | What-if A ε bars + **3D** trails of what-if B: stayed at the small honey vs curious fruit fly |
| 7 | Did it learn well? | Learning curves of step count and honey arrival rate |
| 8 | Timeline | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins & Dayan 1992 · Sutton & Barto 1998 |
| 9 | Code and results | Results table, with code highlighted per line |
| 10 | Summary and the price | First vs after learning side by side, the prices, clear event |

## Rebuilding

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

The cover, the 4 comic panels, the 3 what-if cards, and the thumbnail are 16-bit pixel art generated with Genspark (2026-11-29, prompts in `docs/genspark_prompts.md`, character reference in `docs/refs/`). `cover.py` does not overwrite existing images.

## Folder

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Sources

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Art: character pack fruitfly-lab-expressions.

---
Text · Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 助手小白的 3D 实验室 · EP.10 — 不给答案，只给一滴蜂蜜

> 监督学习（EP.07，有答案）→ 无监督学习（EP.09，无答案）→ **强化学习（用奖励代替答案）**。果蝇在 X1·X2·X3 三个轴的网格空间中飞行，即使没有人告诉答案，也只凭奖励学会去蜂蜜的路。

- 页面：`index.html`（GitHub Pages，单一文件）→ https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html
- 角色：助手小白 · 果蝇研究员（智能体，亲自飞行并试错）· 算盘宝（记录 Q 表）· 博士（漫画，藏蜂蜜的出题者）· 未公开的 X1·X2·X3（剪影）是三个轴的主人
- 问题：**即使只收到奖励而没有答案，也能学会路线吗？**

## 语言

本系列可以用韩语原版与 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址访问则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 实验世界

| 项目 | 数值 |
|---|---|
| 空间 | 7 × 7 × 7 格点 343 处。X1 = x，X2 = y（高度），X3 = z |
| 出发 · 蜂蜜 | (0, 0, 0) → (6, 6, 6)，最短 18 步 |
| 动作 | 沿 x·y·z 方向 ±1（6 种），撞墙则原地不动 |
| 奖励 | 蜂蜜 +1（结束）· 蛛网 −1（结束）· 每步 −0.01 |
| 蛛网 | 整个 x = 3 平面，只有一个孔洞 (3, 5, 1) |
| 学习 | 表格式 Q 学习，α 0.5 · γ 0.95，600 次，种子 0~4 |

## 首次运行结果（五个种子平均，`tools/experiment.py`）

| 项目 | 数值 |
|---|---|
| 随机飞行 | 平均 35.9 步结束，200 次中蜂蜜到达 0%，被蛛网粘住 100% |
| Q 学习后（ε 0） | 平均 **18.0 步**（与最短相同），成功率 **100%** |
| 最近 20 次成功率首次超过 90% 的回合 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2 次** |
| 各 ε 的最后 100 次平均累计奖励（学习中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 两个“如果”（第 6 段“探索”）

**如果 A — 只有一个蜂蜜的世界**（见上表）。Q 从 0 开始时，每步 −0.01，未去过的路（0）看起来比去过的路更好，因此果蝇会自然地四处探索。所以 ε 为 0 最好，随机移动的 ε 则成为学习中扣分的代价。

**如果 B — 在出发点两步远的 (1, 1, 0) 处放一个小蜂蜜 +0.2（到达即结束）**。大蜂蜜的价值（约 0.30）大于小蜂蜜（约 0.18），但先尝到小蜂蜜的果蝇会停在那里。

| 果蝇 | Q 初始值 | ε | 学习后前往大蜂蜜的比例 | 首次找到大蜂蜜的回合（种子 0~4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 未找到 |
| 普通 | 0 | 0.1 | 0% | 未找到 |
| 普通 | 0 | 0.5 | 0% | 未找到 |
| 好奇 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均 88.4） |

仅靠随机移动（ε）无法越过蛛网孔洞，只有“未知之处应该有好东西”而高估初始值（乐观初始化）的果蝇找到了大蜂蜜。

## 核心数字

| 核心数字 | 页面显示值 | 复现代码原始值 |
|---|---|---|
| 步数 · 随机 → 学习后（最短 18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率超过 90% 的学习回合 | **259 次** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 如果 B · 前往大蜂蜜的比例，普通 → 好奇的果蝇 | **0% → 100%** | 0.0 → 1.0 |

其他：首次尝到蜂蜜的回合 108 · 137 · 142 · 125 · 138 → 平均 130 · 学习后位置价值 V 出发 0.302 · 蛛网孔洞 0.596

## 段落（第 0 段漫画 + 10 段，台词 41 句 + 漫画 4 格）

| # | 段落 | 场景 |
|---|---|---|
| 0 | 漫画中的情况 | 漫画 4 格（博士藏蜂蜜 → 果蝇被蛛网粘住 → 空算盘 → 坐标网格） |
| 1 | 开场：不给答案，只给蜂蜜 | **3D** 最初的飞行（灰色，蛛网）→ 学习后的飞行（金色，18 步） |
| 2 | 状态空间与奖励 | **3D** 三个轴 = 位置，行动6个方向，奖励，Q表2,058个 |
| 3 | 回合与累计奖励 | **3D** 随机飞行五次 + 折扣率 γ 曲线 |
| 4 | 价值 V：彩色云 | **3D** 用位置价值为 343 处着色的云 |
| 5 | Q 学习：箭头田 | **3D** 学习 0~600 次快照中的最优动作箭头 |
| 6 | 探索：两个“如果” | 如果 A 的 ε 柱状图 + **3D** 如果 B 停留在小蜂蜜的轨迹 vs 好奇的果蝇 |
| 7 | 学得好吗？ | 步数与蜂蜜到达率学习曲线 |
| 8 | 年表 | 贝尔曼 1957 · 萨顿 1988 · 沃特金斯 1989 · 沃特金斯·达扬 1992 · 萨顿·巴托 1998 |
| 9 | 代码与结果 | 结果表，每行高亮对应代码 |
| 10 | 总结与代价 | 最初与学习后并列，代价，通关事件 |

## 重新制作

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

封面、漫画 4 格、如果卡片 3 张与缩略图为 Genspark 16 位像素画（2026-11-29，提示词 `docs/genspark_prompts.md`，角色原版 `docs/refs/`）。`cover.py` 在已有图片时不会覆盖。

## 文件夹

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出处

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 图：角色包 fruitfly-lab-expressions。

---
文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 · EP.10 — 正解の代わりにハチミツひと滴

> 教師あり学習（EP.07、正解あり）→ 教師なし学習（EP.09、正解なし）→ **強化学習（正解の代わりに報酬）**。ショウジョウバエがX1・X2・X3の3軸の格子空間を飛び、誰も正解を教えなくても、報酬だけでハチミツへの道を学びます。

- ページ：`index.html`（GitHub Pages、1ファイル） → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html
- 登場人物：助手ハル · ショウジョウバエ研究員（エージェント、自ら飛んで試行錯誤） · アバボット（Q表の記録係） · 博士（マンガ、ハチミツを隠した出題者） · 未公開の仲間X1・X2・X3（シルエット）は3軸の持ち主
- 問い：**正解がなく報酬だけを受け取っても、道を学べるだろうか？**

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 実験の世界

| 項目 | 値 |
|---|---|
| 空間 | 7 × 7 × 7の格子点343か所。X1 = x、X2 = y（高さ）、X3 = z |
| 出発 · ハチミツ | (0, 0, 0) → (6, 6, 6)、最短18歩 |
| 行動 | x・y・zの方向に±1（6種類）、壁にぶつかればその場にとどまる |
| 報酬 | ハチミツ +1（終わり）· クモの巣 −1（終わり）· 1歩 −0.01 |
| クモの巣 | x = 3の面全体、穴ひとつ (3, 5, 1) |
| 学習 | 表形式Q学習、α 0.5 · γ 0.95、600回、シード0〜4 |

## 最初の実行結果（5シードの平均、`tools/experiment.py`）

| 何 | 値 |
|---|---|
| ランダムな飛行 | 平均35.9歩で終わり、200回中ハチミツ到達0%、クモの巣に引っかかる100% |
| Q学習後（ε 0） | 平均 **18.0歩**（最短と同じ）、成功 **100%** |
| 直近20回の成功率が初めて90%を超えた回 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2回** |
| εごとの最後100回の平均累積報酬（学習中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 2つの「もし」（6番目のパート「探索」）

**「もし」A — ハチミツがひとつだけの世界**（上の表）。Qを0から開始すると、1歩ごとに−0.01のため、まだ行っていない道（0）が行った道より良く見え、ショウジョウバエは自然と動き回ります。そのため ε 0が最も良く、でたらめに動くεは学習中に点数を下げる代償になります。

**「もし」B — 出発から2歩の横 (1, 1, 0) に小さなハチミツ +0.2（着いたら終わり）**。大きなハチミツの値（約0.30）は小さなハチミツ（約0.18）より大きいのですが、小さなハチミツを先に味わったショウジョウバエはそこに留まってしまいます。

| ショウジョウバエ | Qの初期値 | ε | 学習後に大きなハチミツへ行く割合 | 大きなハチミツを初めて見つけた回（シード0〜4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 見つからず |
| 普通 | 0 | 0.1 | 0% | 見つからず |
| 普通 | 0 | 0.5 | 0% | 見つからず |
| 好奇心 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均88.4） |

でたらめな動き（ε）だけでは、クモの巣の穴の向こうまで届きませんでした。「分からない場所には良いものがあるはず」と期待を高く始めたショウジョウバエ（楽観的初期値）だけが、大きなハチミツを見つけました。

## 要の数字

| 要の数字 | 画面の値 | 再現コードの元の値 |
|---|---|---|
| 歩数 · ランダム → 学習後（最短18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率90%を超えた学習の回 | **259回** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 「もし」B · 大きなハチミツへ行く割合、普通 → 好奇心のあるショウジョウバエ | **0% → 100%** | 0.0 → 1.0 |

その他：ハチミツを初めて味わった回 108 · 137 · 142 · 125 · 138 → 平均130 · 学習後の場所の価値V 出発 0.302 · クモの巣の穴 0.596

## パート（0番のマンガ + 10個、セリフ41個 + マンガ4）

| # | パート | 場面 |
|---|---|---|
| 0 | マンガで見る状況 | マンガ4コマ（博士がハチミツを隠す → クモの巣に引っかかるショウジョウバエ → 空のそろばん → 座標格子） |
| 1 | 導入：正解の代わりにハチミツ | **3D** 最初の飛行（灰色、クモの巣）→ 学習後の飛行（金色、18歩） |
| 2 | 状態空間と報酬 | **3D** 3軸 = 位置、行動6方向、報酬、Q表2,058個 |
| 3 | エピソードと累積報酬 | **3D** ランダムな飛行5回 + 割引率γの曲線 |
| 4 | 価値V：色の雲 | **3D** 343か所を価値で塗った雲 |
| 5 | Q学習：矢印の畑 | **3D** 学習0〜600回のスナップショットの最善行動の矢印 |
| 6 | 探索：2つの「もし」 | 「もし」Aのεの棒 + **3D** 「もし」B 小さなハチミツにとどまった軌跡 vs 好奇心のあるショウジョウバエ |
| 7 | ちゃんと学べたかな？ | 歩数・ハチミツ到達割合の学習曲線 |
| 8 | 年表 | ベルマン1957 · サットン1988 · ワトキンス1989 · ワトキンス・ダヤン1992 · サットン・バルトー1998 |
| 9 | コードと結果 | 結果表、行ごとにコードを強調 |
| 10 | まとめと代償 | 最初 と 学習後 を並べる、代償、クリアのイベント |

## 作り直す

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

表紙・マンガ4コマ・「もし」カード3枚・サムネイルはGenspark 16ビットのピクセルアートです（2026-11-29、指示文 `docs/genspark_prompts.md`、キャラクターの正本 `docs/refs/`）。`cover.py` は絵があれば上書きしません。

## フォルダ

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出典

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 絵：キャラクターパック fruitfly-lab-expressions.

---
文 · 安相善（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi · EP.10 — shakar oʻrniga asal tomchisi

> Nazoratli oʻrganish (EP.07, javob bor) → nazoratsiz oʻrganish (EP.09, javob yoʻq) → **mustahkamlovchi oʻrganish (javob oʻrniga mukofot)**. Ari X1·X2·X3 uch oʻqli panjara fazosida uchadi va hech kim javobni aytmasa ham faqat mukofotlar bilan asal yoʻlini oʻrganadi.

- Sahifa: `index.html` (GitHub Pages, bitta fayl) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html
- Ishtirokchilar: yordamchi Haru · ari tadqiqotchisi (agent, oʻzi uchib xato-tuzatish orqali oʻrganadi) · AbaBot (Q-jadval yozuvchisi) · doktor (komiks, asalni yashirgan tuzuvchi) · hali ochilmagan X1·X2·X3 (siluet) — uch oʻqning egalari
- Savol: **Javobsiz, faqat mukofot bilan ham yoʻlni oʻrganish mumkinmi?**

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki oʻng pastki 🌐 bannerdan tanlanadi. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tajriba dunyosi

| Element | Qiymat |
|---|---|
| Fazo | 7 × 7 × 7 panjara nuqtasi, 343 joy. X1 = x, X2 = y (balandlik), X3 = z |
| Boshlanish · asal | (0, 0, 0) → (6, 6, 6), eng qisqa 18 qadam |
| Harakat | x·y·z boʻylab ±1 (6 xil), devorga urilsa joyida qoladi |
| Mukofot | Asal +1 (tugash) · oʻrgimchak toʻri −1 (tugash) · bir qadam −0.01 |
| Oʻrgimchak toʻri | Butun x = 3 tekisligi, bitta teshik (3, 5, 1) |
| Oʻrganish | Jadval usulidagi Q-oʻrganish, α 0.5 · γ 0.95, 600 marta, urugʻ 0–4 |

## Birinchi ishga tushirish natijasi (besh urugʻ oʻrtachasi, `tools/experiment.py`)

| Nima | Qiymat |
|---|---|
| Tasodifiy uchish | Oʻrtacha 35.9 qadamda tugaydi, 200 tadan asal 0%, oʻrgimchak toʻriga ilinish 100% |
| Q-oʻrganishdan keyin (ε 0) | Oʻrtacha **18.0 qadam** (eng qisqa bilan teng), muvaffaqiyat **100%** |
| Oxirgi 20 uchishdagi muvaffaqiyat birinchi marta 90% dan oshgan uchish | 230 · 290 · 278 · 261 · 237 → oʻrtacha **259.2 marta** |
| ε boʻyicha oxirgi 100 ta oʻrtacha yigʻilgan mukofot (oʻrganish davomida) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Ikki «agar» (6-qism «tadqiqot»)

**Agar A — faqat bitta asal boʻlgan dunyo** (yuqoridagi jadval). Q ni 0 dan boshlasak, har qadamda −0.01 boʻlgani uchun hali bormagan yoʻl (0) bordan yaxshi koʻrinib, ari oʻzi aylanadi. Shuning uchun ε 0 eng yaxshi, tasodifiy harakat qilgan ε esa oʻrganish davomida ballni kamaytiradi.

**Agar B — boshlanishdan ikki qadam narida (1, 1, 0) kichik asal +0.2 (yetganda tugaydi)**. Katta asalning qiymati (taxminan 0.30) kichik asalnikidan (taxminan 0.18) katta, ammo kichik asalni birinchi tatigan ari oʻsha yerda qolib ketadi.

| Pashsha | Q boshlangʻich qiymati | ε | Oʻrganishdan keyin katta asalga borish ulushi | Katta asalni birinchi topgan uchish (urugʻ 0–4) |
|---|---|---|---|---|
| Oddiy | 0 | 0 | **0%** | Topilmadi |
| Oddiy | 0 | 0.1 | 0% | Topilmadi |
| Oddiy | 0 | 0.5 | 0% | Topilmadi |
| Qiziquvchan | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (oʻrtacha 88.4) |

Faqat tasodifiy harakat (ε) bilan oʻrgimchak toʻri teshigidan narigi tomonga yetib boʻlmadi. «Noma'lum joyda yaxshi narsa bor» deb boshlangʻich qiymatni yuqori qoʻygan ari (optimistik boshlangʻich qiymat) faqat katta asalni topdi.

## Asosiy raqamlar

| Asosiy raqamlar | Ekrandagi qiymat | Takrorlash kodidagi asl qiymat |
|---|---|---|
| Qadamlar soni · tasodifiy → oʻrganishdan keyin (eng qisqa 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| 90% dan oshgan oʻrganish uchishi | **259 marta** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Agar B · katta asalga borish ulushi, oddiy → qiziquvchan ari | **0% → 100%** | 0.0 → 1.0 |

Boshqa: asalni birinchi tatgan uchish 108 · 137 · 142 · 125 · 138 → oʻrtacha 130 · oʻrganishdan keyingi joy qiymati V: boshlanish 0.302 · oʻrgimchak toʻri teshigi 0.596

## Qismlar (0-komiks + 10 ta, replika 41 ta + komiks 4)

| # | Qism | Sahna |
|---|---|---|
| 0 | Komikslarda vaziyat | 4 komiks kadr (doktor asalni yashiradi → oʻrgimchak toʻriga ilingan ari → boʻsh hisobchot → koordinata panjarasi) |
| 1 | Kirish: javobsiz, asal bilan | **3D** Birinchi uchish (kulrang, oʻrgimchak toʻri) → oʻrganishdan keyingi uchish (oltin, 18 qadam) |
| 2 | Holat fazosi va mukofot | **3D** Uchta oʻq = joy, 6 ta harakat yoʻnalishi, mukofot, 2 058 ta Q-jadval raqami |
| 3 | Epizod va yigʻilgan mukofot | **3D** Beshta tasodifiy uchish + chegirma koeffitsienti γ egri chizigʻi |
| 4 | Qiymat V: rangli bulut | **3D** 343 joyni qiymat boʻyicha boʻyagan bulut |
| 5 | Q-oʻrganish: oʻqli dala | **3D** 0–600 marta oʻrganish suratlaridagi eng yaxshi harakat oʻqlari |
| 6 | Tadqiqot: ikki «agar» | Agar A ε ustunlari + **3D** agar B kichik asalda qolgan iz va qiziquvchan ari |
| 7 | Yaxshi oʻrgandimmi? | Qadamlar va asalga yetish ulushi egri chizigʻi |
| 8 | Xronologiya | Bellman 1957 · Sutton 1988 · Vatkins 1989 · Vatkins–Dayan 1992 · Sutton–Barto 1998 |
| 9 | Kod va natija | Natijalar jadvali, har qator kodi ajratib koʻrsatilgan |
| 10 | Xulosa va narx | Birinchi va oʻrganishdan keyingi uchish yonma-yon, narx, yakuniy hodisa |

## Qayta yaratish

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Muqova, 4 komiks kadr, 3 «agar» kartasi va miniatyura — Genspark 16-bit piksel rasmi (2026-11-29, buyruq `docs/genspark_prompts.md`, belgi asl nusxalari `docs/refs/`). `cover.py` rasm bor boʻlsa uni qayta yozmaydi.

## Papka

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Manba

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Rasmlar: belgilar toʻplami fruitfly-lab-expressions.

---
Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория ассистента Ха-ру · EP.10 — не эталон, а капля мёда

> Обучение с учителем (EP.07, есть ответы) → обучение без учителя (EP.09, ответов нет) → **обучение с подкреплением (вместо ответа — награда)**. Дрозофила летает по решётке трёх осей X1·X2·X3, и даже без подсказок ответов учится находить мёд только по наградам.

- Страница: `index.html` (GitHub Pages, один файл) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html
- Действующие лица: ассистент Ха-ру · дрозофила-исследователь (агент, учится методом проб и ошибок) · АбаБот (ведёт таблицу Q) · Доктор (комикс, спрятал мёд) · X1–X3 (ещё не открытые члены команды, хозяева трёх осей)
- Вопрос: **можно ли научиться находить путь, получая только награды, без правильных ответов?**

## Язык

Эта серия доступна на корейском оригинале и на шести других языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Если вы зашли по адресу перевода, страница открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` (или другой код).
- Файлы версий языков имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Экспериментальный мир

| Пункт | Значение |
|---|---|
| Пространство | Сетка 7 × 7 × 7 точек: 343 клетки. X1 = x, X2 = y (высота), X3 = z |
| Старт · мёд | (0, 0, 0) → (6, 6, 6), минимум 18 шагов |
| Действия | ±1 по осям x, y, z (6 вариантов), в стену — остаётся на месте |
| Награды | мёд +1 (конец) · паутина −1 (конец) · шаг −0.01 |
| Паутина | вся плоскость x = 3, одна дыра (3, 5, 1) |
| Обучение | Табличное Q-обучение, α 0.5 · γ 0.95, 600 эпизодов, сиды 0–4 |

## Первые результаты (среднее по 5 сидам, `tools/experiment.py`)

| Что | Значение |
|---|---|
| Полёт наугад | в среднем 35.9 шага до конца, из 200 полётов мёд 0%, паутина 100% |
| После обучения Q-обучения (ε 0) | в среднем **18.0 шагов** (как минимум), успех **100%** |
| Полёт, на котором успех за последние 20 полётов впервые превысил 90% | 230 · 290 · 278 · 261 · 237 → в среднем **259.2 полёта** |
| Средняя суммарная награда по ε за последние 100 полётов (при обучении) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Два «а что если» (часть 6 «Исследование»)

**Что если A — мир с одним мёдом** (таблица выше). Если Q стартует с 0, при шаге −0.01 непроверенный путь (0) кажется лучше пройденного, и дрозофила сама бродит. Поэтому ε 0 лучше всего, а случайные движения при ε — это потеря очков во время обучения.

**Что если B — маленький мёд +0.2 в двух шагах от старта (1, 1, 0), после него эпизод заканчивается**. Ценность большого мёда (около 0.30) выше маленького (около 0.18), но дрозофила, попробовавшая маленький мёд первой, остаётся рядом с ним.

| Дрозофила | Стартовое значение Q | ε | Доля движения к большому мёду после обучения | Полёт, на котором впервые найден большой мёд (сиды 0–4) |
|---|---|---|---|---|
| обычная | 0 | 0 | **0%** | не найден |
| обычная | 0 | 0.1 | 0% | не найден |
| обычная | 0 | 0.5 | 0% | не найден |
| любопытная | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (в среднем 88.4) |

Одних случайных движений (ε) не хватило, чтобы перелететь через дыру в паутине. Только дрозофила, которая начала с высоких ожиданий «в неизвестном есть что-то хорошее» (оптимистичная инициализация), нашла большой мёд.

## Ключевые числа

| Ключевые числа | Значение на экране | Исходное значение кода |
|---|---|---|
| Число шагов · наугад → после обучения (минимум 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Полёт обучения, на котором успех впервые превысил 90% | **259** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Что если B · доля движения к большому мёду, обычная → любопытная дрозофила | **0% → 100%** | 0.0 → 1.0 |

Прочее: полёты, на которых впервые найден мёд — 108 · 137 · 142 · 125 · 138 → в среднем 130 · ценность клетки V после обучения: старт 0.302 · клетка у дыры 0.596

## Части (часть 0 — комикс + 10 частей, 41 реплика + 4 кадра комикса)

| # | Часть | Сцена |
|---|---|---|
| 0 | Ситуация в комиксе | Комикс из 4 кадров (Доктор прячет мёд → дрозофила застряла в паутине → пустые счёты → координатная сетка) |
| 1 | Вступление: не эталон, а мёд | **3D** первый полёт (серый, паутина) → полёт после обучения (золотой, 18 шагов) |
| 2 | Пространство состояний и награды | **3D**: три оси = положение, шесть действий, награда, таблица Q из 2 058 чисел |
| 3 | Эпизоды и суммарная награда | **3D** пять полётов наугад + кривая коэффициента дисконтирования γ |
| 4 | Ценность V: облако цветов | **3D** 343 клетки, окрашенные ценностью |
| 5 | Q-обучение: поле стрелок | **3D** стрелки лучших действий на снимках обучения 0–600 полётов |
| 6 | Исследование: два «а что если» | Полоски ε для «что если A» + **3D** «что если B»: след застрявшей на маленьком мёде обычной дрозофилы и любопытной |
| 7 | Ты хорошо выучила? | Кривые обучения: число шагов и доля прилётов к мёду |
| 8 | Хронология | Беллман 1957 · Саттон 1988 · Уоткинс 1989 · Уоткинс и Даян 1992 · Саттон и Барто 1998 |
| 9 | Код и результаты | Таблица результатов, код подсвечен по строкам |
| 10 | Итоги и цена | Рядом первый полёт и полёт после обучения, цена, финишное событие |

## Как воссоздать

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Обложка, комикс из 4 кадров, 3 карточки «что если» и миниатюра — иллюстрации в 16-битном пиксель-арте от Genspark (2026-11-29, инструкции `docs/genspark_prompts.md`, эталон персонажей `docs/refs/`). `cover.py` не перезаписывает существующие изображения.

## Папка

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Источник

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Рисунки: набор персонажей fruitfly-lab-expressions.

---
Текст · Ан Сансун (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru · EP.10 — Không đáp án, chỉ một giọt mật ong

> Học có giám sát (EP.07, có đáp án) → Học không giám sát (EP.09, không đáp án) → **Học tăng cường (phần thưởng thay cho đáp án)**. Ruồi giấm bay trong không gian lưới ba trục X1·X2·X3, và dù không ai chỉ đáp án, nó vẫn học đường đến mật ong chỉ bằng phần thưởng.

- Trang: `index.html` (GitHub Pages, một tệp) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html
- Nhân vật: trợ lý Haru · ruồi giấm nghiên cứu viên (tác nhân, tự bay và thử sai) · AbaBot (ghi bảng Q) · Tiến sĩ (truyện tranh, người ra đề giấu mật ong) · các thành viên chưa công bố X1·X2·X3 (bóng) là chủ của ba trục
- Câu hỏi: **Chỉ nhận phần thưởng mà không có đáp án, có học được đường đi không?**

## Ngôn ngữ

Bộ này có bản gốc tiếng Hàn và sáu bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở ô 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Thế giới thí nghiệm

| Mục | Giá trị |
|---|---|
| Không gian | Lưới 7 × 7 × 7 gồm 343 điểm. X1 = x, X2 = y (độ cao), X3 = z |
| Xuất phát · mật ong | (0, 0, 0) → (6, 6, 6), ngắn nhất 18 bước |
| Hành động | ±1 theo hướng x·y·z (6 loại), đụng tường thì đứng yên |
| Phần thưởng | Mật ong +1 (kết thúc) · mạng nhện −1 (kết thúc) · mỗi bước −0.01 |
| Mạng nhện | Toàn bộ mặt phẳng x = 3, một lỗ duy nhất (3, 5, 1) |
| Học | Q-learning bảng, α 0.5 · γ 0.95, 600 lượt, seed 0~4 |

## Kết quả chạy đầu tiên (trung bình 5 seed, `tools/experiment.py`)

| Gì | Giá trị |
|---|---|
| Bay ngẫu nhiên | Trung bình 35.9 bước thì kết thúc, trong 200 lần mật ong đến 0%, vướng mạng nhện 100% |
| Sau học Q-learning (ε 0) | Trung bình **18.0 bước** (bằng mức ngắn nhất), thành công **100%** |
| Lần mà tỉ lệ thành công 20 lần gần nhất lần đầu vượt 90% | 230 · 290 · 278 · 261 · 237 → trung bình **259.2 lần** |
| Phần thưởng tích lũy trung bình 100 lần cuối theo ε (khi học) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Hai 'giả thiết' (phần 6 'Thăm dò')

**Giả thiết A — thế giới chỉ có một mật ong** (bảng trên). Khi bắt đầu Q từ 0, mỗi bước −0.01 nên đường chưa đi (0) trông tốt hơn đường đã đi, ruồi tự đi thăm dò. Vì vậy ε 0 tốt nhất, còn đi ngẫu nhiên theo ε là cái giá làm giảm điểm khi học.

**Giả thiết B — mật nhỏ +0.2 đặt cách xuất phát hai bước ở (1, 1, 0) (đến là kết thúc)**. Giá trị mật lớn (khoảng 0.30) lớn hơn mật nhỏ (khoảng 0.18), nhưng ruồi đã nếm mật nhỏ trước sẽ đứng lại đó.

| Ruồi giấm | Giá trị bắt đầu của Q | ε | Tỉ lệ đi đến mật lớn sau khi học | Lần đầu tìm thấy mật lớn (seed 0~4) |
|---|---|---|---|---|
| Thường | 0 | 0 | **0%** | Không tìm thấy |
| Thường | 0 | 0.1 | 0% | Không tìm thấy |
| Thường | 0 | 0.5 | 0% | Không tìm thấy |
| Tò mò | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (trung bình 88.4) |

Chỉ bằng di chuyển ngẫu nhiên (ε) thì không vượt được qua lỗ mạng nhện, chỉ có ruồi bắt đầu với kỳ vọng cao (khởi tạo lạc quan) "chỗ chưa biết chắc có thứ tốt" mới tìm được mật lớn.

## Con số cốt lõi

| Con số cốt lõi | Giá trị trên màn hình | Giá trị gốc của mã tái lập |
|---|---|---|
| Số bước · ngẫu nhiên → sau học (ngắn nhất 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Lần học mà tỉ lệ thành công vượt 90% | **259 lần** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Giả thiết B · tỉ lệ đi đến mật lớn, ruồi thường → ruồi tò mò | **0% → 100%** | 0.0 → 1.0 |

Khác: lần đầu nếm mật 108 · 137 · 142 · 125 · 138 → trung bình 130 · giá trị ô sau học V xuất phát 0.302 · lỗ mạng nhện 0.596

## Phần (truyện 0 + 10 phần, 41 câu thoại + truyện 4)

| # | Phần | Cảnh |
|---|---|---|
| 0 | Tình huống bằng truyện tranh | Truyện 4 khung (Tiến sĩ giấu mật → ruồi vướng mạng nhện → bảng tính trống → lưới tọa độ) |
| 1 | Mở đầu: không đáp án, chỉ mật ong | **3D** Lần bay đầu (xám, mạng nhện) → lần bay sau khi học (vàng, 18 bước) |
| 2 | Không gian trạng thái và phần thưởng | **3D** ba trục = vị trí, 6 hướng hành động, phần thưởng, bảng Q 2.058 ô |
| 3 | Tập và phần thưởng tích lũy | **3D** Năm lần bay ngẫu nhiên + đường cong chiết khấu γ |
| 4 | Giá trị V: đám mây màu | **3D** Đám mây tô 343 ô theo giá trị ô |
| 5 | Q-learning: bãi mũi tên | **3D** Mũi tên hành động tốt nhất ở ảnh chụp lần 0~600 |
| 6 | Thăm dò: hai giả thiết | Thanh ε giả thiết A + **3D** vệt ở mật nhỏ giả thiết B: ruồi thường so với ruồi tò mò |
| 7 | Đã học tốt chưa? | Đường cong học: số bước và tỉ lệ đến mật ong |
| 8 | Dòng thời gian | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins·Dayan 1992 · Sutton·Barto 1998 |
| 9 | Mã và kết quả | Bảng kết quả, làm sáng mã tương ứng từng dòng |
| 10 | Tổng kết và cái giá | Đặt cạnh nhau lần đầu và sau học, cái giá, sự kiện hoàn thành |

## Làm lại

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Bìa, truyện 4 khung, 3 thẻ giả thiết và ảnh thu nhỏ là tranh pixel 16-bit từ Genspark (2026-11-29, chỉ dẫn `docs/genspark_prompts.md`, bản chuẩn nhân vật `docs/refs/`). `cover.py` không ghi đè khi đã có tranh.

## Thư mục

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Nguồn

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Hình: bộ nhân vật fruitfly-lab-expressions.

---
Văn · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 助手小白的 3D 实验室 · EP.10 — 不给答案，只给一滴蜂蜜

> 监督学习（EP.07，有答案）→ 无监督学习（EP.09，无答案）→ **强化学习（用奖励代替答案）**。果蝇在 X1·X2·X3 三个轴的网格空间中飞行，即使没有人告诉答案，也只凭奖励学会去蜂蜜的路。

- 页面：`index.html`（GitHub Pages，单一文件）→ https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html
- 角色：助手小白 · 果蝇研究员（智能体，亲自飞行并试错）· 算盘宝（记录 Q 表）· 博士（漫画，藏蜂蜜的出题者）· 未公开的 X1·X2·X3（剪影）是三个轴的主人
- 问题：**即使只收到奖励而没有答案，也能学会路线吗？**

## 语言

本系列可以用韩语原版与 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址访问则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 实验世界

| 项目 | 数值 |
|---|---|
| 空间 | 7 × 7 × 7 格点 343 处。X1 = x，X2 = y（高度），X3 = z |
| 出发 · 蜂蜜 | (0, 0, 0) → (6, 6, 6)，最短 18 步 |
| 动作 | 沿 x·y·z 方向 ±1（6 种），撞墙则原地不动 |
| 奖励 | 蜂蜜 +1（结束）· 蛛网 −1（结束）· 每步 −0.01 |
| 蛛网 | 整个 x = 3 平面，只有一个孔洞 (3, 5, 1) |
| 学习 | 表格式 Q 学习，α 0.5 · γ 0.95，600 次，种子 0~4 |

## 首次运行结果（五个种子平均，`tools/experiment.py`）

| 项目 | 数值 |
|---|---|
| 随机飞行 | 平均 35.9 步结束，200 次中蜂蜜到达 0%，被蛛网粘住 100% |
| Q 学习后（ε 0） | 平均 **18.0 步**（与最短相同），成功率 **100%** |
| 最近 20 次成功率首次超过 90% 的回合 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2 次** |
| 各 ε 的最后 100 次平均累计奖励（学习中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 两个“如果”（第 6 段“探索”）

**如果 A — 只有一个蜂蜜的世界**（见上表）。Q 从 0 开始时，每步 −0.01，未去过的路（0）看起来比去过的路更好，因此果蝇会自然地四处探索。所以 ε 为 0 最好，随机移动的 ε 则成为学习中扣分的代价。

**如果 B — 在出发点两步远的 (1, 1, 0) 处放一个小蜂蜜 +0.2（到达即结束）**。大蜂蜜的价值（约 0.30）大于小蜂蜜（约 0.18），但先尝到小蜂蜜的果蝇会停在那里。

| 果蝇 | Q 初始值 | ε | 学习后前往大蜂蜜的比例 | 首次找到大蜂蜜的回合（种子 0~4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 未找到 |
| 普通 | 0 | 0.1 | 0% | 未找到 |
| 普通 | 0 | 0.5 | 0% | 未找到 |
| 好奇 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均 88.4） |

仅靠随机移动（ε）无法越过蛛网孔洞，只有“未知之处应该有好东西”而高估初始值（乐观初始化）的果蝇找到了大蜂蜜。

## 核心数字

| 核心数字 | 页面显示值 | 复现代码原始值 |
|---|---|---|
| 步数 · 随机 → 学习后（最短 18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率超过 90% 的学习回合 | **259 次** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 如果 B · 前往大蜂蜜的比例，普通 → 好奇的果蝇 | **0% → 100%** | 0.0 → 1.0 |

其他：首次尝到蜂蜜的回合 108 · 137 · 142 · 125 · 138 → 平均 130 · 学习后位置价值 V 出发 0.302 · 蛛网孔洞 0.596

## 段落（第 0 段漫画 + 10 段，台词 41 句 + 漫画 4 格）

| # | 段落 | 场景 |
|---|---|---|
| 0 | 漫画中的情况 | 漫画 4 格（博士藏蜂蜜 → 果蝇被蛛网粘住 → 空算盘 → 坐标网格） |
| 1 | 开场：不给答案，只给蜂蜜 | **3D** 最初的飞行（灰色，蛛网）→ 学习后的飞行（金色，18 步） |
| 2 | 状态空间与奖励 | **3D** 三个轴 = 位置，行动6个方向，奖励，Q表2,058个 |
| 3 | 回合与累计奖励 | **3D** 随机飞行五次 + 折扣率 γ 曲线 |
| 4 | 价值 V：彩色云 | **3D** 用位置价值为 343 处着色的云 |
| 5 | Q 学习：箭头田 | **3D** 学习 0~600 次快照中的最优动作箭头 |
| 6 | 探索：两个“如果” | 如果 A 的 ε 柱状图 + **3D** 如果 B 停留在小蜂蜜的轨迹 vs 好奇的果蝇 |
| 7 | 学得好吗？ | 步数与蜂蜜到达率学习曲线 |
| 8 | 年表 | 贝尔曼 1957 · 萨顿 1988 · 沃特金斯 1989 · 沃特金斯·达扬 1992 · 萨顿·巴托 1998 |
| 9 | 代码与结果 | 结果表，每行高亮对应代码 |
| 10 | 总结与代价 | 最初与学习后并列，代价，通关事件 |

## 重新制作

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

封面、漫画 4 格、如果卡片 3 张与缩略图为 Genspark 16 位像素画（2026-11-29，提示词 `docs/genspark_prompts.md`，角色原版 `docs/refs/`）。`cover.py` 在已有图片时不会覆盖。

## 文件夹

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出处

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 图：角色包 fruitfly-lab-expressions。

---
文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0

---

<a id="en"></a>

# Assistant Haru's 3D Lab · EP.10 — A drop of honey instead of answers

> Supervised learning (EP.07, with answers) → unsupervised learning (EP.09, no answers) → **reinforcement learning (rewards instead of answers)**. A fruit fly flies through a grid space with three axes X1, X2, and X3, and learns the route to honey from rewards alone, even though no one tells it the answer.

- Page: `index.html` (GitHub Pages, one file) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html
- Cast: Assistant Haru · the Fruit Fly Researcher (agent, learns by trial and error from flying itself) · AbaBot (keeps the Q-table records) · the Doctor (comic, the quizmaster who hid the honey) · the unreleased family X1·X2·X3 (silhouettes), the owners of the three axes
- Question: **Can it learn the path from rewards alone, with no answers?**

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first visit the Korean page and your browser language is supported, it moves you to that language edition. If you open a translated URL, it opens as is.
- Add `?lang=en` or similar to the end of the address to open that language directly.
- Language edition files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Experiment world

| Item | Value |
|---|---|
| Space | 343 grid points in a 7 × 7 × 7 grid. X1 = x, X2 = y (height), X3 = z |
| Start · honey | (0, 0, 0) → (6, 6, 6), shortest 18 steps |
| Actions | ±1 along x, y, z (6 actions); bumping into a wall keeps it in place |
| Rewards | Honey +1 (end) · spider web −1 (end) · each step −0.01 |
| Spider web | The whole plane x = 3, with a single hole (3, 5, 1) |
| Learning | Tabular Q-learning, α 0.5 · γ 0.95, 600 episodes, seeds 0–4 |

## First run results (average of 5 seeds, `tools/experiment.py`)

| What | Value |
|---|---|
| Random flight | Ends in 35.9 steps on average; honey arrival 0% out of 200 flights; caught in the web 100% |
| Q-learning after learning (ε 0) | Averages **18.0 steps** (same as the shortest), success **100%** |
| The episode where the 20-episode success rate first passed 90% | 230 · 290 · 278 · 261 · 237 → average **259.2 episodes** |
| Average cumulative reward per ε over the last 100 episodes of learning | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Two "what-ifs" (part 6, "Exploration")

**What-if A — a world with only one honey** (table above). Starting Q at 0 with −0.01 per step makes unexplored paths (0) look better than paths already taken, so the fruit fly wanders on its own. That's why ε 0 works best, and random movement with a larger ε becomes a cost that lowers the score during learning.

**What-if B — a small honey +0.2 two steps beside the start at (1, 1, 0)** (reaching it ends the episode). The big honey's value (about 0.30) is larger than the small one's (about 0.18), but a fruit fly that tasted the small honey first stays there.

| Fruit Fly | Starting Q value | ε | Rate of going to the big honey after learning | Episode of first finding the big honey (seeds 0–4) |
|---|---|---|---|---|
| Ordinary | 0 | 0 | **0%** | Never found |
| Ordinary | 0 | 0.1 | 0% | Never found |
| Ordinary | 0 | 0.5 | 0% | Never found |
| Curious | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (average 88.4) |

Random movement (ε) alone never reached past the spider web hole; only the fruit fly that started with high hopes that "something good must be in unknown places" (optimistic initial values) found the big honey.

## Key numbers

| Key numbers | On screen | Original value from the reproduction code |
|---|---|---|
| Steps · random → after learning (shortest 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Learning episode where the success rate passed 90% | **259 episodes** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| What-if B · rate of going to big honey, ordinary → curious fruit fly | **0% → 100%** | 0.0 → 1.0 |

Others: episodes of first tasting the honey 108 · 137 · 142 · 125 · 138 → average 130 · value V after learning: start 0.302 · hole 0.596

## Parts (comic 0 + 10 more; 41 lines of dialogue + 4 comic panels)

| # | Part | Scene |
|---|---|---|
| 0 | The situation in comic form | Four comic panels (the Doctor hides the honey → the fruit fly caught in the web → a blank abacus → the coordinate grid) |
| 1 | Intro: honey instead of answers | **3D** First flight (gray, web) → flight after learning (gold, 18 steps) |
| 2 | State space and rewards | **3D** Three axes = position, six action directions, reward, 2,058 Q-table entries |
| 3 | Episodes and cumulative reward | **3D** Five random flights + discount factor γ curve |
| 4 | Value V: the color cloud | **3D** A cloud coloring the 343 positions by their values |
| 5 | Q-learning: the arrow field | **3D** Arrows of the best action across snapshots at 0–600 episodes |
| 6 | Exploration: two what-ifs | What-if A ε bars + **3D** trails of what-if B: stayed at the small honey vs curious fruit fly |
| 7 | Did it learn well? | Learning curves of step count and honey arrival rate |
| 8 | Timeline | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins & Dayan 1992 · Sutton & Barto 1998 |
| 9 | Code and results | Results table, with code highlighted per line |
| 10 | Summary and the price | First vs after learning side by side, the prices, clear event |

## Rebuilding

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

The cover, the 4 comic panels, the 3 what-if cards, and the thumbnail are 16-bit pixel art generated with Genspark (2026-11-29, prompts in `docs/genspark_prompts.md`, character reference in `docs/refs/`). `cover.py` does not overwrite existing images.

## Folder

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Sources

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Art: character pack fruitfly-lab-expressions.

---
Text · Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 助手小白的 3D 实验室 · EP.10 — 不给答案，只给一滴蜂蜜

> 监督学习（EP.07，有答案）→ 无监督学习（EP.09，无答案）→ **强化学习（用奖励代替答案）**。果蝇在 X1·X2·X3 三个轴的网格空间中飞行，即使没有人告诉答案，也只凭奖励学会去蜂蜜的路。

- 页面：`index.html`（GitHub Pages，单一文件）→ https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html
- 角色：助手小白 · 果蝇研究员（智能体，亲自飞行并试错）· 算盘宝（记录 Q 表）· 博士（漫画，藏蜂蜜的出题者）· 未公开的 X1·X2·X3（剪影）是三个轴的主人
- 问题：**即使只收到奖励而没有答案，也能学会路线吗？**

## 语言

本系列可以用韩语原版与 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址访问则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 实验世界

| 项目 | 数值 |
|---|---|
| 空间 | 7 × 7 × 7 格点 343 处。X1 = x，X2 = y（高度），X3 = z |
| 出发 · 蜂蜜 | (0, 0, 0) → (6, 6, 6)，最短 18 步 |
| 动作 | 沿 x·y·z 方向 ±1（6 种），撞墙则原地不动 |
| 奖励 | 蜂蜜 +1（结束）· 蛛网 −1（结束）· 每步 −0.01 |
| 蛛网 | 整个 x = 3 平面，只有一个孔洞 (3, 5, 1) |
| 学习 | 表格式 Q 学习，α 0.5 · γ 0.95，600 次，种子 0~4 |

## 首次运行结果（五个种子平均，`tools/experiment.py`）

| 项目 | 数值 |
|---|---|
| 随机飞行 | 平均 35.9 步结束，200 次中蜂蜜到达 0%，被蛛网粘住 100% |
| Q 学习后（ε 0） | 平均 **18.0 步**（与最短相同），成功率 **100%** |
| 最近 20 次成功率首次超过 90% 的回合 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2 次** |
| 各 ε 的最后 100 次平均累计奖励（学习中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 两个“如果”（第 6 段“探索”）

**如果 A — 只有一个蜂蜜的世界**（见上表）。Q 从 0 开始时，每步 −0.01，未去过的路（0）看起来比去过的路更好，因此果蝇会自然地四处探索。所以 ε 为 0 最好，随机移动的 ε 则成为学习中扣分的代价。

**如果 B — 在出发点两步远的 (1, 1, 0) 处放一个小蜂蜜 +0.2（到达即结束）**。大蜂蜜的价值（约 0.30）大于小蜂蜜（约 0.18），但先尝到小蜂蜜的果蝇会停在那里。

| 果蝇 | Q 初始值 | ε | 学习后前往大蜂蜜的比例 | 首次找到大蜂蜜的回合（种子 0~4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 未找到 |
| 普通 | 0 | 0.1 | 0% | 未找到 |
| 普通 | 0 | 0.5 | 0% | 未找到 |
| 好奇 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均 88.4） |

仅靠随机移动（ε）无法越过蛛网孔洞，只有“未知之处应该有好东西”而高估初始值（乐观初始化）的果蝇找到了大蜂蜜。

## 核心数字

| 核心数字 | 页面显示值 | 复现代码原始值 |
|---|---|---|
| 步数 · 随机 → 学习后（最短 18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率超过 90% 的学习回合 | **259 次** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 如果 B · 前往大蜂蜜的比例，普通 → 好奇的果蝇 | **0% → 100%** | 0.0 → 1.0 |

其他：首次尝到蜂蜜的回合 108 · 137 · 142 · 125 · 138 → 平均 130 · 学习后位置价值 V 出发 0.302 · 蛛网孔洞 0.596

## 段落（第 0 段漫画 + 10 段，台词 41 句 + 漫画 4 格）

| # | 段落 | 场景 |
|---|---|---|
| 0 | 漫画中的情况 | 漫画 4 格（博士藏蜂蜜 → 果蝇被蛛网粘住 → 空算盘 → 坐标网格） |
| 1 | 开场：不给答案，只给蜂蜜 | **3D** 最初的飞行（灰色，蛛网）→ 学习后的飞行（金色，18 步） |
| 2 | 状态空间与奖励 | **3D** 三个轴 = 位置，行动6个方向，奖励，Q表2,058个 |
| 3 | 回合与累计奖励 | **3D** 随机飞行五次 + 折扣率 γ 曲线 |
| 4 | 价值 V：彩色云 | **3D** 用位置价值为 343 处着色的云 |
| 5 | Q 学习：箭头田 | **3D** 学习 0~600 次快照中的最优动作箭头 |
| 6 | 探索：两个“如果” | 如果 A 的 ε 柱状图 + **3D** 如果 B 停留在小蜂蜜的轨迹 vs 好奇的果蝇 |
| 7 | 学得好吗？ | 步数与蜂蜜到达率学习曲线 |
| 8 | 年表 | 贝尔曼 1957 · 萨顿 1988 · 沃特金斯 1989 · 沃特金斯·达扬 1992 · 萨顿·巴托 1998 |
| 9 | 代码与结果 | 结果表，每行高亮对应代码 |
| 10 | 总结与代价 | 最初与学习后并列，代价，通关事件 |

## 重新制作

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

封面、漫画 4 格、如果卡片 3 张与缩略图为 Genspark 16 位像素画（2026-11-29，提示词 `docs/genspark_prompts.md`，角色原版 `docs/refs/`）。`cover.py` 在已有图片时不会覆盖。

## 文件夹

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出处

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 图：角色包 fruitfly-lab-expressions。

---
文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 · EP.10 — 正解の代わりにハチミツひと滴

> 教師あり学習（EP.07、正解あり）→ 教師なし学習（EP.09、正解なし）→ **強化学習（正解の代わりに報酬）**。ショウジョウバエがX1・X2・X3の3軸の格子空間を飛び、誰も正解を教えなくても、報酬だけでハチミツへの道を学びます。

- ページ：`index.html`（GitHub Pages、1ファイル） → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html
- 登場人物：助手ハル · ショウジョウバエ研究員（エージェント、自ら飛んで試行錯誤） · アバボット（Q表の記録係） · 博士（マンガ、ハチミツを隠した出題者） · 未公開の仲間X1・X2・X3（シルエット）は3軸の持ち主
- 問い：**正解がなく報酬だけを受け取っても、道を学べるだろうか？**

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 実験の世界

| 項目 | 値 |
|---|---|
| 空間 | 7 × 7 × 7の格子点343か所。X1 = x、X2 = y（高さ）、X3 = z |
| 出発 · ハチミツ | (0, 0, 0) → (6, 6, 6)、最短18歩 |
| 行動 | x・y・zの方向に±1（6種類）、壁にぶつかればその場にとどまる |
| 報酬 | ハチミツ +1（終わり）· クモの巣 −1（終わり）· 1歩 −0.01 |
| クモの巣 | x = 3の面全体、穴ひとつ (3, 5, 1) |
| 学習 | 表形式Q学習、α 0.5 · γ 0.95、600回、シード0〜4 |

## 最初の実行結果（5シードの平均、`tools/experiment.py`）

| 何 | 値 |
|---|---|
| ランダムな飛行 | 平均35.9歩で終わり、200回中ハチミツ到達0%、クモの巣に引っかかる100% |
| Q学習後（ε 0） | 平均 **18.0歩**（最短と同じ）、成功 **100%** |
| 直近20回の成功率が初めて90%を超えた回 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2回** |
| εごとの最後100回の平均累積報酬（学習中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 2つの「もし」（6番目のパート「探索」）

**「もし」A — ハチミツがひとつだけの世界**（上の表）。Qを0から開始すると、1歩ごとに−0.01のため、まだ行っていない道（0）が行った道より良く見え、ショウジョウバエは自然と動き回ります。そのため ε 0が最も良く、でたらめに動くεは学習中に点数を下げる代償になります。

**「もし」B — 出発から2歩の横 (1, 1, 0) に小さなハチミツ +0.2（着いたら終わり）**。大きなハチミツの値（約0.30）は小さなハチミツ（約0.18）より大きいのですが、小さなハチミツを先に味わったショウジョウバエはそこに留まってしまいます。

| ショウジョウバエ | Qの初期値 | ε | 学習後に大きなハチミツへ行く割合 | 大きなハチミツを初めて見つけた回（シード0〜4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 見つからず |
| 普通 | 0 | 0.1 | 0% | 見つからず |
| 普通 | 0 | 0.5 | 0% | 見つからず |
| 好奇心 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均88.4） |

でたらめな動き（ε）だけでは、クモの巣の穴の向こうまで届きませんでした。「分からない場所には良いものがあるはず」と期待を高く始めたショウジョウバエ（楽観的初期値）だけが、大きなハチミツを見つけました。

## 要の数字

| 要の数字 | 画面の値 | 再現コードの元の値 |
|---|---|---|
| 歩数 · ランダム → 学習後（最短18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率90%を超えた学習の回 | **259回** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 「もし」B · 大きなハチミツへ行く割合、普通 → 好奇心のあるショウジョウバエ | **0% → 100%** | 0.0 → 1.0 |

その他：ハチミツを初めて味わった回 108 · 137 · 142 · 125 · 138 → 平均130 · 学習後の場所の価値V 出発 0.302 · クモの巣の穴 0.596

## パート（0番のマンガ + 10個、セリフ41個 + マンガ4）

| # | パート | 場面 |
|---|---|---|
| 0 | マンガで見る状況 | マンガ4コマ（博士がハチミツを隠す → クモの巣に引っかかるショウジョウバエ → 空のそろばん → 座標格子） |
| 1 | 導入：正解の代わりにハチミツ | **3D** 最初の飛行（灰色、クモの巣）→ 学習後の飛行（金色、18歩） |
| 2 | 状態空間と報酬 | **3D** 3軸 = 位置、行動6方向、報酬、Q表2,058個 |
| 3 | エピソードと累積報酬 | **3D** ランダムな飛行5回 + 割引率γの曲線 |
| 4 | 価値V：色の雲 | **3D** 343か所を価値で塗った雲 |
| 5 | Q学習：矢印の畑 | **3D** 学習0〜600回のスナップショットの最善行動の矢印 |
| 6 | 探索：2つの「もし」 | 「もし」Aのεの棒 + **3D** 「もし」B 小さなハチミツにとどまった軌跡 vs 好奇心のあるショウジョウバエ |
| 7 | ちゃんと学べたかな？ | 歩数・ハチミツ到達割合の学習曲線 |
| 8 | 年表 | ベルマン1957 · サットン1988 · ワトキンス1989 · ワトキンス・ダヤン1992 · サットン・バルトー1998 |
| 9 | コードと結果 | 結果表、行ごとにコードを強調 |
| 10 | まとめと代償 | 最初 と 学習後 を並べる、代償、クリアのイベント |

## 作り直す

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

表紙・マンガ4コマ・「もし」カード3枚・サムネイルはGenspark 16ビットのピクセルアートです（2026-11-29、指示文 `docs/genspark_prompts.md`、キャラクターの正本 `docs/refs/`）。`cover.py` は絵があれば上書きしません。

## フォルダ

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出典

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 絵：キャラクターパック fruitfly-lab-expressions.

---
文 · 安相善（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi · EP.10 — shakar oʻrniga asal tomchisi

> Nazoratli oʻrganish (EP.07, javob bor) → nazoratsiz oʻrganish (EP.09, javob yoʻq) → **mustahkamlovchi oʻrganish (javob oʻrniga mukofot)**. Ari X1·X2·X3 uch oʻqli panjara fazosida uchadi va hech kim javobni aytmasa ham faqat mukofotlar bilan asal yoʻlini oʻrganadi.

- Sahifa: `index.html` (GitHub Pages, bitta fayl) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html
- Ishtirokchilar: yordamchi Haru · ari tadqiqotchisi (agent, oʻzi uchib xato-tuzatish orqali oʻrganadi) · AbaBot (Q-jadval yozuvchisi) · doktor (komiks, asalni yashirgan tuzuvchi) · hali ochilmagan X1·X2·X3 (siluet) — uch oʻqning egalari
- Savol: **Javobsiz, faqat mukofot bilan ham yoʻlni oʻrganish mumkinmi?**

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki oʻng pastki 🌐 bannerdan tanlanadi. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tajriba dunyosi

| Element | Qiymat |
|---|---|
| Fazo | 7 × 7 × 7 panjara nuqtasi, 343 joy. X1 = x, X2 = y (balandlik), X3 = z |
| Boshlanish · asal | (0, 0, 0) → (6, 6, 6), eng qisqa 18 qadam |
| Harakat | x·y·z boʻylab ±1 (6 xil), devorga urilsa joyida qoladi |
| Mukofot | Asal +1 (tugash) · oʻrgimchak toʻri −1 (tugash) · bir qadam −0.01 |
| Oʻrgimchak toʻri | Butun x = 3 tekisligi, bitta teshik (3, 5, 1) |
| Oʻrganish | Jadval usulidagi Q-oʻrganish, α 0.5 · γ 0.95, 600 marta, urugʻ 0–4 |

## Birinchi ishga tushirish natijasi (besh urugʻ oʻrtachasi, `tools/experiment.py`)

| Nima | Qiymat |
|---|---|
| Tasodifiy uchish | Oʻrtacha 35.9 qadamda tugaydi, 200 tadan asal 0%, oʻrgimchak toʻriga ilinish 100% |
| Q-oʻrganishdan keyin (ε 0) | Oʻrtacha **18.0 qadam** (eng qisqa bilan teng), muvaffaqiyat **100%** |
| Oxirgi 20 uchishdagi muvaffaqiyat birinchi marta 90% dan oshgan uchish | 230 · 290 · 278 · 261 · 237 → oʻrtacha **259.2 marta** |
| ε boʻyicha oxirgi 100 ta oʻrtacha yigʻilgan mukofot (oʻrganish davomida) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Ikki «agar» (6-qism «tadqiqot»)

**Agar A — faqat bitta asal boʻlgan dunyo** (yuqoridagi jadval). Q ni 0 dan boshlasak, har qadamda −0.01 boʻlgani uchun hali bormagan yoʻl (0) bordan yaxshi koʻrinib, ari oʻzi aylanadi. Shuning uchun ε 0 eng yaxshi, tasodifiy harakat qilgan ε esa oʻrganish davomida ballni kamaytiradi.

**Agar B — boshlanishdan ikki qadam narida (1, 1, 0) kichik asal +0.2 (yetganda tugaydi)**. Katta asalning qiymati (taxminan 0.30) kichik asalnikidan (taxminan 0.18) katta, ammo kichik asalni birinchi tatigan ari oʻsha yerda qolib ketadi.

| Pashsha | Q boshlangʻich qiymati | ε | Oʻrganishdan keyin katta asalga borish ulushi | Katta asalni birinchi topgan uchish (urugʻ 0–4) |
|---|---|---|---|---|
| Oddiy | 0 | 0 | **0%** | Topilmadi |
| Oddiy | 0 | 0.1 | 0% | Topilmadi |
| Oddiy | 0 | 0.5 | 0% | Topilmadi |
| Qiziquvchan | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (oʻrtacha 88.4) |

Faqat tasodifiy harakat (ε) bilan oʻrgimchak toʻri teshigidan narigi tomonga yetib boʻlmadi. «Noma'lum joyda yaxshi narsa bor» deb boshlangʻich qiymatni yuqori qoʻygan ari (optimistik boshlangʻich qiymat) faqat katta asalni topdi.

## Asosiy raqamlar

| Asosiy raqamlar | Ekrandagi qiymat | Takrorlash kodidagi asl qiymat |
|---|---|---|
| Qadamlar soni · tasodifiy → oʻrganishdan keyin (eng qisqa 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| 90% dan oshgan oʻrganish uchishi | **259 marta** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Agar B · katta asalga borish ulushi, oddiy → qiziquvchan ari | **0% → 100%** | 0.0 → 1.0 |

Boshqa: asalni birinchi tatgan uchish 108 · 137 · 142 · 125 · 138 → oʻrtacha 130 · oʻrganishdan keyingi joy qiymati V: boshlanish 0.302 · oʻrgimchak toʻri teshigi 0.596

## Qismlar (0-komiks + 10 ta, replika 41 ta + komiks 4)

| # | Qism | Sahna |
|---|---|---|
| 0 | Komikslarda vaziyat | 4 komiks kadr (doktor asalni yashiradi → oʻrgimchak toʻriga ilingan ari → boʻsh hisobchot → koordinata panjarasi) |
| 1 | Kirish: javobsiz, asal bilan | **3D** Birinchi uchish (kulrang, oʻrgimchak toʻri) → oʻrganishdan keyingi uchish (oltin, 18 qadam) |
| 2 | Holat fazosi va mukofot | **3D** Uchta oʻq = joy, 6 ta harakat yoʻnalishi, mukofot, 2 058 ta Q-jadval raqami |
| 3 | Epizod va yigʻilgan mukofot | **3D** Beshta tasodifiy uchish + chegirma koeffitsienti γ egri chizigʻi |
| 4 | Qiymat V: rangli bulut | **3D** 343 joyni qiymat boʻyicha boʻyagan bulut |
| 5 | Q-oʻrganish: oʻqli dala | **3D** 0–600 marta oʻrganish suratlaridagi eng yaxshi harakat oʻqlari |
| 6 | Tadqiqot: ikki «agar» | Agar A ε ustunlari + **3D** agar B kichik asalda qolgan iz va qiziquvchan ari |
| 7 | Yaxshi oʻrgandimmi? | Qadamlar va asalga yetish ulushi egri chizigʻi |
| 8 | Xronologiya | Bellman 1957 · Sutton 1988 · Vatkins 1989 · Vatkins–Dayan 1992 · Sutton–Barto 1998 |
| 9 | Kod va natija | Natijalar jadvali, har qator kodi ajratib koʻrsatilgan |
| 10 | Xulosa va narx | Birinchi va oʻrganishdan keyingi uchish yonma-yon, narx, yakuniy hodisa |

## Qayta yaratish

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Muqova, 4 komiks kadr, 3 «agar» kartasi va miniatyura — Genspark 16-bit piksel rasmi (2026-11-29, buyruq `docs/genspark_prompts.md`, belgi asl nusxalari `docs/refs/`). `cover.py` rasm bor boʻlsa uni qayta yozmaydi.

## Papka

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Manba

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Rasmlar: belgilar toʻplami fruitfly-lab-expressions.

---
Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория ассистента Ха-ру · EP.10 — не эталон, а капля мёда

> Обучение с учителем (EP.07, есть ответы) → обучение без учителя (EP.09, ответов нет) → **обучение с подкреплением (вместо ответа — награда)**. Дрозофила летает по решётке трёх осей X1·X2·X3, и даже без подсказок ответов учится находить мёд только по наградам.

- Страница: `index.html` (GitHub Pages, один файл) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html
- Действующие лица: ассистент Ха-ру · дрозофила-исследователь (агент, учится методом проб и ошибок) · АбаБот (ведёт таблицу Q) · Доктор (комикс, спрятал мёд) · X1–X3 (ещё не открытые члены команды, хозяева трёх осей)
- Вопрос: **можно ли научиться находить путь, получая только награды, без правильных ответов?**

## Язык

Эта серия доступна на корейском оригинале и на шести других языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Если вы зашли по адресу перевода, страница открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` (или другой код).
- Файлы версий языков имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Экспериментальный мир

| Пункт | Значение |
|---|---|
| Пространство | Сетка 7 × 7 × 7 точек: 343 клетки. X1 = x, X2 = y (высота), X3 = z |
| Старт · мёд | (0, 0, 0) → (6, 6, 6), минимум 18 шагов |
| Действия | ±1 по осям x, y, z (6 вариантов), в стену — остаётся на месте |
| Награды | мёд +1 (конец) · паутина −1 (конец) · шаг −0.01 |
| Паутина | вся плоскость x = 3, одна дыра (3, 5, 1) |
| Обучение | Табличное Q-обучение, α 0.5 · γ 0.95, 600 эпизодов, сиды 0–4 |

## Первые результаты (среднее по 5 сидам, `tools/experiment.py`)

| Что | Значение |
|---|---|
| Полёт наугад | в среднем 35.9 шага до конца, из 200 полётов мёд 0%, паутина 100% |
| После обучения Q-обучения (ε 0) | в среднем **18.0 шагов** (как минимум), успех **100%** |
| Полёт, на котором успех за последние 20 полётов впервые превысил 90% | 230 · 290 · 278 · 261 · 237 → в среднем **259.2 полёта** |
| Средняя суммарная награда по ε за последние 100 полётов (при обучении) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Два «а что если» (часть 6 «Исследование»)

**Что если A — мир с одним мёдом** (таблица выше). Если Q стартует с 0, при шаге −0.01 непроверенный путь (0) кажется лучше пройденного, и дрозофила сама бродит. Поэтому ε 0 лучше всего, а случайные движения при ε — это потеря очков во время обучения.

**Что если B — маленький мёд +0.2 в двух шагах от старта (1, 1, 0), после него эпизод заканчивается**. Ценность большого мёда (около 0.30) выше маленького (около 0.18), но дрозофила, попробовавшая маленький мёд первой, остаётся рядом с ним.

| Дрозофила | Стартовое значение Q | ε | Доля движения к большому мёду после обучения | Полёт, на котором впервые найден большой мёд (сиды 0–4) |
|---|---|---|---|---|
| обычная | 0 | 0 | **0%** | не найден |
| обычная | 0 | 0.1 | 0% | не найден |
| обычная | 0 | 0.5 | 0% | не найден |
| любопытная | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (в среднем 88.4) |

Одних случайных движений (ε) не хватило, чтобы перелететь через дыру в паутине. Только дрозофила, которая начала с высоких ожиданий «в неизвестном есть что-то хорошее» (оптимистичная инициализация), нашла большой мёд.

## Ключевые числа

| Ключевые числа | Значение на экране | Исходное значение кода |
|---|---|---|
| Число шагов · наугад → после обучения (минимум 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Полёт обучения, на котором успех впервые превысил 90% | **259** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Что если B · доля движения к большому мёду, обычная → любопытная дрозофила | **0% → 100%** | 0.0 → 1.0 |

Прочее: полёты, на которых впервые найден мёд — 108 · 137 · 142 · 125 · 138 → в среднем 130 · ценность клетки V после обучения: старт 0.302 · клетка у дыры 0.596

## Части (часть 0 — комикс + 10 частей, 41 реплика + 4 кадра комикса)

| # | Часть | Сцена |
|---|---|---|
| 0 | Ситуация в комиксе | Комикс из 4 кадров (Доктор прячет мёд → дрозофила застряла в паутине → пустые счёты → координатная сетка) |
| 1 | Вступление: не эталон, а мёд | **3D** первый полёт (серый, паутина) → полёт после обучения (золотой, 18 шагов) |
| 2 | Пространство состояний и награды | **3D**: три оси = положение, шесть действий, награда, таблица Q из 2 058 чисел |
| 3 | Эпизоды и суммарная награда | **3D** пять полётов наугад + кривая коэффициента дисконтирования γ |
| 4 | Ценность V: облако цветов | **3D** 343 клетки, окрашенные ценностью |
| 5 | Q-обучение: поле стрелок | **3D** стрелки лучших действий на снимках обучения 0–600 полётов |
| 6 | Исследование: два «а что если» | Полоски ε для «что если A» + **3D** «что если B»: след застрявшей на маленьком мёде обычной дрозофилы и любопытной |
| 7 | Ты хорошо выучила? | Кривые обучения: число шагов и доля прилётов к мёду |
| 8 | Хронология | Беллман 1957 · Саттон 1988 · Уоткинс 1989 · Уоткинс и Даян 1992 · Саттон и Барто 1998 |
| 9 | Код и результаты | Таблица результатов, код подсвечен по строкам |
| 10 | Итоги и цена | Рядом первый полёт и полёт после обучения, цена, финишное событие |

## Как воссоздать

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Обложка, комикс из 4 кадров, 3 карточки «что если» и миниатюра — иллюстрации в 16-битном пиксель-арте от Genspark (2026-11-29, инструкции `docs/genspark_prompts.md`, эталон персонажей `docs/refs/`). `cover.py` не перезаписывает существующие изображения.

## Папка

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Источник

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Рисунки: набор персонажей fruitfly-lab-expressions.

---
Текст · Ан Сансун (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru · EP.10 — Không đáp án, chỉ một giọt mật ong

> Học có giám sát (EP.07, có đáp án) → Học không giám sát (EP.09, không đáp án) → **Học tăng cường (phần thưởng thay cho đáp án)**. Ruồi giấm bay trong không gian lưới ba trục X1·X2·X3, và dù không ai chỉ đáp án, nó vẫn học đường đến mật ong chỉ bằng phần thưởng.

- Trang: `index.html` (GitHub Pages, một tệp) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html
- Nhân vật: trợ lý Haru · ruồi giấm nghiên cứu viên (tác nhân, tự bay và thử sai) · AbaBot (ghi bảng Q) · Tiến sĩ (truyện tranh, người ra đề giấu mật ong) · các thành viên chưa công bố X1·X2·X3 (bóng) là chủ của ba trục
- Câu hỏi: **Chỉ nhận phần thưởng mà không có đáp án, có học được đường đi không?**

## Ngôn ngữ

Bộ này có bản gốc tiếng Hàn và sáu bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở ô 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Thế giới thí nghiệm

| Mục | Giá trị |
|---|---|
| Không gian | Lưới 7 × 7 × 7 gồm 343 điểm. X1 = x, X2 = y (độ cao), X3 = z |
| Xuất phát · mật ong | (0, 0, 0) → (6, 6, 6), ngắn nhất 18 bước |
| Hành động | ±1 theo hướng x·y·z (6 loại), đụng tường thì đứng yên |
| Phần thưởng | Mật ong +1 (kết thúc) · mạng nhện −1 (kết thúc) · mỗi bước −0.01 |
| Mạng nhện | Toàn bộ mặt phẳng x = 3, một lỗ duy nhất (3, 5, 1) |
| Học | Q-learning bảng, α 0.5 · γ 0.95, 600 lượt, seed 0~4 |

## Kết quả chạy đầu tiên (trung bình 5 seed, `tools/experiment.py`)

| Gì | Giá trị |
|---|---|
| Bay ngẫu nhiên | Trung bình 35.9 bước thì kết thúc, trong 200 lần mật ong đến 0%, vướng mạng nhện 100% |
| Sau học Q-learning (ε 0) | Trung bình **18.0 bước** (bằng mức ngắn nhất), thành công **100%** |
| Lần mà tỉ lệ thành công 20 lần gần nhất lần đầu vượt 90% | 230 · 290 · 278 · 261 · 237 → trung bình **259.2 lần** |
| Phần thưởng tích lũy trung bình 100 lần cuối theo ε (khi học) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Hai 'giả thiết' (phần 6 'Thăm dò')

**Giả thiết A — thế giới chỉ có một mật ong** (bảng trên). Khi bắt đầu Q từ 0, mỗi bước −0.01 nên đường chưa đi (0) trông tốt hơn đường đã đi, ruồi tự đi thăm dò. Vì vậy ε 0 tốt nhất, còn đi ngẫu nhiên theo ε là cái giá làm giảm điểm khi học.

**Giả thiết B — mật nhỏ +0.2 đặt cách xuất phát hai bước ở (1, 1, 0) (đến là kết thúc)**. Giá trị mật lớn (khoảng 0.30) lớn hơn mật nhỏ (khoảng 0.18), nhưng ruồi đã nếm mật nhỏ trước sẽ đứng lại đó.

| Ruồi giấm | Giá trị bắt đầu của Q | ε | Tỉ lệ đi đến mật lớn sau khi học | Lần đầu tìm thấy mật lớn (seed 0~4) |
|---|---|---|---|---|
| Thường | 0 | 0 | **0%** | Không tìm thấy |
| Thường | 0 | 0.1 | 0% | Không tìm thấy |
| Thường | 0 | 0.5 | 0% | Không tìm thấy |
| Tò mò | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (trung bình 88.4) |

Chỉ bằng di chuyển ngẫu nhiên (ε) thì không vượt được qua lỗ mạng nhện, chỉ có ruồi bắt đầu với kỳ vọng cao (khởi tạo lạc quan) "chỗ chưa biết chắc có thứ tốt" mới tìm được mật lớn.

## Con số cốt lõi

| Con số cốt lõi | Giá trị trên màn hình | Giá trị gốc của mã tái lập |
|---|---|---|
| Số bước · ngẫu nhiên → sau học (ngắn nhất 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Lần học mà tỉ lệ thành công vượt 90% | **259 lần** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Giả thiết B · tỉ lệ đi đến mật lớn, ruồi thường → ruồi tò mò | **0% → 100%** | 0.0 → 1.0 |

Khác: lần đầu nếm mật 108 · 137 · 142 · 125 · 138 → trung bình 130 · giá trị ô sau học V xuất phát 0.302 · lỗ mạng nhện 0.596

## Phần (truyện 0 + 10 phần, 41 câu thoại + truyện 4)

| # | Phần | Cảnh |
|---|---|---|
| 0 | Tình huống bằng truyện tranh | Truyện 4 khung (Tiến sĩ giấu mật → ruồi vướng mạng nhện → bảng tính trống → lưới tọa độ) |
| 1 | Mở đầu: không đáp án, chỉ mật ong | **3D** Lần bay đầu (xám, mạng nhện) → lần bay sau khi học (vàng, 18 bước) |
| 2 | Không gian trạng thái và phần thưởng | **3D** ba trục = vị trí, 6 hướng hành động, phần thưởng, bảng Q 2.058 ô |
| 3 | Tập và phần thưởng tích lũy | **3D** Năm lần bay ngẫu nhiên + đường cong chiết khấu γ |
| 4 | Giá trị V: đám mây màu | **3D** Đám mây tô 343 ô theo giá trị ô |
| 5 | Q-learning: bãi mũi tên | **3D** Mũi tên hành động tốt nhất ở ảnh chụp lần 0~600 |
| 6 | Thăm dò: hai giả thiết | Thanh ε giả thiết A + **3D** vệt ở mật nhỏ giả thiết B: ruồi thường so với ruồi tò mò |
| 7 | Đã học tốt chưa? | Đường cong học: số bước và tỉ lệ đến mật ong |
| 8 | Dòng thời gian | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins·Dayan 1992 · Sutton·Barto 1998 |
| 9 | Mã và kết quả | Bảng kết quả, làm sáng mã tương ứng từng dòng |
| 10 | Tổng kết và cái giá | Đặt cạnh nhau lần đầu và sau học, cái giá, sự kiện hoàn thành |

## Làm lại

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Bìa, truyện 4 khung, 3 thẻ giả thiết và ảnh thu nhỏ là tranh pixel 16-bit từ Genspark (2026-11-29, chỉ dẫn `docs/genspark_prompts.md`, bản chuẩn nhân vật `docs/refs/`). `cover.py` không ghi đè khi đã có tranh.

## Thư mục

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Nguồn

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Hình: bộ nhân vật fruitfly-lab-expressions.

---
Văn · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# ハルの3次元実験室 · EP.10 — 正解の代わりにハチミツひと滴

> 教師あり学習（EP.07、正解あり）→ 教師なし学習（EP.09、正解なし）→ **強化学習（正解の代わりに報酬）**。ショウジョウバエがX1・X2・X3の3軸の格子空間を飛び、誰も正解を教えなくても、報酬だけでハチミツへの道を学びます。

- ページ：`index.html`（GitHub Pages、1ファイル） → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html
- 登場人物：助手ハル · ショウジョウバエ研究員（エージェント、自ら飛んで試行錯誤） · アバボット（Q表の記録係） · 博士（マンガ、ハチミツを隠した出題者） · 未公開の仲間X1・X2・X3（シルエット）は3軸の持ち主
- 問い：**正解がなく報酬だけを受け取っても、道を学べるだろうか？**

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 実験の世界

| 項目 | 値 |
|---|---|
| 空間 | 7 × 7 × 7の格子点343か所。X1 = x、X2 = y（高さ）、X3 = z |
| 出発 · ハチミツ | (0, 0, 0) → (6, 6, 6)、最短18歩 |
| 行動 | x・y・zの方向に±1（6種類）、壁にぶつかればその場にとどまる |
| 報酬 | ハチミツ +1（終わり）· クモの巣 −1（終わり）· 1歩 −0.01 |
| クモの巣 | x = 3の面全体、穴ひとつ (3, 5, 1) |
| 学習 | 表形式Q学習、α 0.5 · γ 0.95、600回、シード0〜4 |

## 最初の実行結果（5シードの平均、`tools/experiment.py`）

| 何 | 値 |
|---|---|
| ランダムな飛行 | 平均35.9歩で終わり、200回中ハチミツ到達0%、クモの巣に引っかかる100% |
| Q学習後（ε 0） | 平均 **18.0歩**（最短と同じ）、成功 **100%** |
| 直近20回の成功率が初めて90%を超えた回 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2回** |
| εごとの最後100回の平均累積報酬（学習中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 2つの「もし」（6番目のパート「探索」）

**「もし」A — ハチミツがひとつだけの世界**（上の表）。Qを0から開始すると、1歩ごとに−0.01のため、まだ行っていない道（0）が行った道より良く見え、ショウジョウバエは自然と動き回ります。そのため ε 0が最も良く、でたらめに動くεは学習中に点数を下げる代償になります。

**「もし」B — 出発から2歩の横 (1, 1, 0) に小さなハチミツ +0.2（着いたら終わり）**。大きなハチミツの値（約0.30）は小さなハチミツ（約0.18）より大きいのですが、小さなハチミツを先に味わったショウジョウバエはそこに留まってしまいます。

| ショウジョウバエ | Qの初期値 | ε | 学習後に大きなハチミツへ行く割合 | 大きなハチミツを初めて見つけた回（シード0〜4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 見つからず |
| 普通 | 0 | 0.1 | 0% | 見つからず |
| 普通 | 0 | 0.5 | 0% | 見つからず |
| 好奇心 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均88.4） |

でたらめな動き（ε）だけでは、クモの巣の穴の向こうまで届きませんでした。「分からない場所には良いものがあるはず」と期待を高く始めたショウジョウバエ（楽観的初期値）だけが、大きなハチミツを見つけました。

## 要の数字

| 要の数字 | 画面の値 | 再現コードの元の値 |
|---|---|---|
| 歩数 · ランダム → 学習後（最短18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率90%を超えた学習の回 | **259回** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 「もし」B · 大きなハチミツへ行く割合、普通 → 好奇心のあるショウジョウバエ | **0% → 100%** | 0.0 → 1.0 |

その他：ハチミツを初めて味わった回 108 · 137 · 142 · 125 · 138 → 平均130 · 学習後の場所の価値V 出発 0.302 · クモの巣の穴 0.596

## パート（0番のマンガ + 10個、セリフ41個 + マンガ4）

| # | パート | 場面 |
|---|---|---|
| 0 | マンガで見る状況 | マンガ4コマ（博士がハチミツを隠す → クモの巣に引っかかるショウジョウバエ → 空のそろばん → 座標格子） |
| 1 | 導入：正解の代わりにハチミツ | **3D** 最初の飛行（灰色、クモの巣）→ 学習後の飛行（金色、18歩） |
| 2 | 状態空間と報酬 | **3D** 3軸 = 位置、行動6方向、報酬、Q表2,058個 |
| 3 | エピソードと累積報酬 | **3D** ランダムな飛行5回 + 割引率γの曲線 |
| 4 | 価値V：色の雲 | **3D** 343か所を価値で塗った雲 |
| 5 | Q学習：矢印の畑 | **3D** 学習0〜600回のスナップショットの最善行動の矢印 |
| 6 | 探索：2つの「もし」 | 「もし」Aのεの棒 + **3D** 「もし」B 小さなハチミツにとどまった軌跡 vs 好奇心のあるショウジョウバエ |
| 7 | ちゃんと学べたかな？ | 歩数・ハチミツ到達割合の学習曲線 |
| 8 | 年表 | ベルマン1957 · サットン1988 · ワトキンス1989 · ワトキンス・ダヤン1992 · サットン・バルトー1998 |
| 9 | コードと結果 | 結果表、行ごとにコードを強調 |
| 10 | まとめと代償 | 最初 と 学習後 を並べる、代償、クリアのイベント |

## 作り直す

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

表紙・マンガ4コマ・「もし」カード3枚・サムネイルはGenspark 16ビットのピクセルアートです（2026-11-29、指示文 `docs/genspark_prompts.md`、キャラクターの正本 `docs/refs/`）。`cover.py` は絵があれば上書きしません。

## フォルダ

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出典

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 絵：キャラクターパック fruitfly-lab-expressions.

---
文 · 安相善（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="en"></a>

# Assistant Haru's 3D Lab · EP.10 — A drop of honey instead of answers

> Supervised learning (EP.07, with answers) → unsupervised learning (EP.09, no answers) → **reinforcement learning (rewards instead of answers)**. A fruit fly flies through a grid space with three axes X1, X2, and X3, and learns the route to honey from rewards alone, even though no one tells it the answer.

- Page: `index.html` (GitHub Pages, one file) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html
- Cast: Assistant Haru · the Fruit Fly Researcher (agent, learns by trial and error from flying itself) · AbaBot (keeps the Q-table records) · the Doctor (comic, the quizmaster who hid the honey) · the unreleased family X1·X2·X3 (silhouettes), the owners of the three axes
- Question: **Can it learn the path from rewards alone, with no answers?**

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first visit the Korean page and your browser language is supported, it moves you to that language edition. If you open a translated URL, it opens as is.
- Add `?lang=en` or similar to the end of the address to open that language directly.
- Language edition files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Experiment world

| Item | Value |
|---|---|
| Space | 343 grid points in a 7 × 7 × 7 grid. X1 = x, X2 = y (height), X3 = z |
| Start · honey | (0, 0, 0) → (6, 6, 6), shortest 18 steps |
| Actions | ±1 along x, y, z (6 actions); bumping into a wall keeps it in place |
| Rewards | Honey +1 (end) · spider web −1 (end) · each step −0.01 |
| Spider web | The whole plane x = 3, with a single hole (3, 5, 1) |
| Learning | Tabular Q-learning, α 0.5 · γ 0.95, 600 episodes, seeds 0–4 |

## First run results (average of 5 seeds, `tools/experiment.py`)

| What | Value |
|---|---|
| Random flight | Ends in 35.9 steps on average; honey arrival 0% out of 200 flights; caught in the web 100% |
| Q-learning after learning (ε 0) | Averages **18.0 steps** (same as the shortest), success **100%** |
| The episode where the 20-episode success rate first passed 90% | 230 · 290 · 278 · 261 · 237 → average **259.2 episodes** |
| Average cumulative reward per ε over the last 100 episodes of learning | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Two "what-ifs" (part 6, "Exploration")

**What-if A — a world with only one honey** (table above). Starting Q at 0 with −0.01 per step makes unexplored paths (0) look better than paths already taken, so the fruit fly wanders on its own. That's why ε 0 works best, and random movement with a larger ε becomes a cost that lowers the score during learning.

**What-if B — a small honey +0.2 two steps beside the start at (1, 1, 0)** (reaching it ends the episode). The big honey's value (about 0.30) is larger than the small one's (about 0.18), but a fruit fly that tasted the small honey first stays there.

| Fruit Fly | Starting Q value | ε | Rate of going to the big honey after learning | Episode of first finding the big honey (seeds 0–4) |
|---|---|---|---|---|
| Ordinary | 0 | 0 | **0%** | Never found |
| Ordinary | 0 | 0.1 | 0% | Never found |
| Ordinary | 0 | 0.5 | 0% | Never found |
| Curious | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (average 88.4) |

Random movement (ε) alone never reached past the spider web hole; only the fruit fly that started with high hopes that "something good must be in unknown places" (optimistic initial values) found the big honey.

## Key numbers

| Key numbers | On screen | Original value from the reproduction code |
|---|---|---|
| Steps · random → after learning (shortest 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Learning episode where the success rate passed 90% | **259 episodes** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| What-if B · rate of going to big honey, ordinary → curious fruit fly | **0% → 100%** | 0.0 → 1.0 |

Others: episodes of first tasting the honey 108 · 137 · 142 · 125 · 138 → average 130 · value V after learning: start 0.302 · hole 0.596

## Parts (comic 0 + 10 more; 41 lines of dialogue + 4 comic panels)

| # | Part | Scene |
|---|---|---|
| 0 | The situation in comic form | Four comic panels (the Doctor hides the honey → the fruit fly caught in the web → a blank abacus → the coordinate grid) |
| 1 | Intro: honey instead of answers | **3D** First flight (gray, web) → flight after learning (gold, 18 steps) |
| 2 | State space and rewards | **3D** Three axes = position, six action directions, reward, 2,058 Q-table entries |
| 3 | Episodes and cumulative reward | **3D** Five random flights + discount factor γ curve |
| 4 | Value V: the color cloud | **3D** A cloud coloring the 343 positions by their values |
| 5 | Q-learning: the arrow field | **3D** Arrows of the best action across snapshots at 0–600 episodes |
| 6 | Exploration: two what-ifs | What-if A ε bars + **3D** trails of what-if B: stayed at the small honey vs curious fruit fly |
| 7 | Did it learn well? | Learning curves of step count and honey arrival rate |
| 8 | Timeline | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins & Dayan 1992 · Sutton & Barto 1998 |
| 9 | Code and results | Results table, with code highlighted per line |
| 10 | Summary and the price | First vs after learning side by side, the prices, clear event |

## Rebuilding

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

The cover, the 4 comic panels, the 3 what-if cards, and the thumbnail are 16-bit pixel art generated with Genspark (2026-11-29, prompts in `docs/genspark_prompts.md`, character reference in `docs/refs/`). `cover.py` does not overwrite existing images.

## Folder

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Sources

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Art: character pack fruitfly-lab-expressions.

---
Text · Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 助手小白的 3D 实验室 · EP.10 — 不给答案，只给一滴蜂蜜

> 监督学习（EP.07，有答案）→ 无监督学习（EP.09，无答案）→ **强化学习（用奖励代替答案）**。果蝇在 X1·X2·X3 三个轴的网格空间中飞行，即使没有人告诉答案，也只凭奖励学会去蜂蜜的路。

- 页面：`index.html`（GitHub Pages，单一文件）→ https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html
- 角色：助手小白 · 果蝇研究员（智能体，亲自飞行并试错）· 算盘宝（记录 Q 表）· 博士（漫画，藏蜂蜜的出题者）· 未公开的 X1·X2·X3（剪影）是三个轴的主人
- 问题：**即使只收到奖励而没有答案，也能学会路线吗？**

## 语言

本系列可以用韩语原版与 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址访问则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 实验世界

| 项目 | 数值 |
|---|---|
| 空间 | 7 × 7 × 7 格点 343 处。X1 = x，X2 = y（高度），X3 = z |
| 出发 · 蜂蜜 | (0, 0, 0) → (6, 6, 6)，最短 18 步 |
| 动作 | 沿 x·y·z 方向 ±1（6 种），撞墙则原地不动 |
| 奖励 | 蜂蜜 +1（结束）· 蛛网 −1（结束）· 每步 −0.01 |
| 蛛网 | 整个 x = 3 平面，只有一个孔洞 (3, 5, 1) |
| 学习 | 表格式 Q 学习，α 0.5 · γ 0.95，600 次，种子 0~4 |

## 首次运行结果（五个种子平均，`tools/experiment.py`）

| 项目 | 数值 |
|---|---|
| 随机飞行 | 平均 35.9 步结束，200 次中蜂蜜到达 0%，被蛛网粘住 100% |
| Q 学习后（ε 0） | 平均 **18.0 步**（与最短相同），成功率 **100%** |
| 最近 20 次成功率首次超过 90% 的回合 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2 次** |
| 各 ε 的最后 100 次平均累计奖励（学习中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 两个“如果”（第 6 段“探索”）

**如果 A — 只有一个蜂蜜的世界**（见上表）。Q 从 0 开始时，每步 −0.01，未去过的路（0）看起来比去过的路更好，因此果蝇会自然地四处探索。所以 ε 为 0 最好，随机移动的 ε 则成为学习中扣分的代价。

**如果 B — 在出发点两步远的 (1, 1, 0) 处放一个小蜂蜜 +0.2（到达即结束）**。大蜂蜜的价值（约 0.30）大于小蜂蜜（约 0.18），但先尝到小蜂蜜的果蝇会停在那里。

| 果蝇 | Q 初始值 | ε | 学习后前往大蜂蜜的比例 | 首次找到大蜂蜜的回合（种子 0~4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 未找到 |
| 普通 | 0 | 0.1 | 0% | 未找到 |
| 普通 | 0 | 0.5 | 0% | 未找到 |
| 好奇 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均 88.4） |

仅靠随机移动（ε）无法越过蛛网孔洞，只有“未知之处应该有好东西”而高估初始值（乐观初始化）的果蝇找到了大蜂蜜。

## 核心数字

| 核心数字 | 页面显示值 | 复现代码原始值 |
|---|---|---|
| 步数 · 随机 → 学习后（最短 18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率超过 90% 的学习回合 | **259 次** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 如果 B · 前往大蜂蜜的比例，普通 → 好奇的果蝇 | **0% → 100%** | 0.0 → 1.0 |

其他：首次尝到蜂蜜的回合 108 · 137 · 142 · 125 · 138 → 平均 130 · 学习后位置价值 V 出发 0.302 · 蛛网孔洞 0.596

## 段落（第 0 段漫画 + 10 段，台词 41 句 + 漫画 4 格）

| # | 段落 | 场景 |
|---|---|---|
| 0 | 漫画中的情况 | 漫画 4 格（博士藏蜂蜜 → 果蝇被蛛网粘住 → 空算盘 → 坐标网格） |
| 1 | 开场：不给答案，只给蜂蜜 | **3D** 最初的飞行（灰色，蛛网）→ 学习后的飞行（金色，18 步） |
| 2 | 状态空间与奖励 | **3D** 三个轴 = 位置，行动6个方向，奖励，Q表2,058个 |
| 3 | 回合与累计奖励 | **3D** 随机飞行五次 + 折扣率 γ 曲线 |
| 4 | 价值 V：彩色云 | **3D** 用位置价值为 343 处着色的云 |
| 5 | Q 学习：箭头田 | **3D** 学习 0~600 次快照中的最优动作箭头 |
| 6 | 探索：两个“如果” | 如果 A 的 ε 柱状图 + **3D** 如果 B 停留在小蜂蜜的轨迹 vs 好奇的果蝇 |
| 7 | 学得好吗？ | 步数与蜂蜜到达率学习曲线 |
| 8 | 年表 | 贝尔曼 1957 · 萨顿 1988 · 沃特金斯 1989 · 沃特金斯·达扬 1992 · 萨顿·巴托 1998 |
| 9 | 代码与结果 | 结果表，每行高亮对应代码 |
| 10 | 总结与代价 | 最初与学习后并列，代价，通关事件 |

## 重新制作

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

封面、漫画 4 格、如果卡片 3 张与缩略图为 Genspark 16 位像素画（2026-11-29，提示词 `docs/genspark_prompts.md`，角色原版 `docs/refs/`）。`cover.py` 在已有图片时不会覆盖。

## 文件夹

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出处

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 图：角色包 fruitfly-lab-expressions。

---
文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 · EP.10 — 正解の代わりにハチミツひと滴

> 教師あり学習（EP.07、正解あり）→ 教師なし学習（EP.09、正解なし）→ **強化学習（正解の代わりに報酬）**。ショウジョウバエがX1・X2・X3の3軸の格子空間を飛び、誰も正解を教えなくても、報酬だけでハチミツへの道を学びます。

- ページ：`index.html`（GitHub Pages、1ファイル） → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html
- 登場人物：助手ハル · ショウジョウバエ研究員（エージェント、自ら飛んで試行錯誤） · アバボット（Q表の記録係） · 博士（マンガ、ハチミツを隠した出題者） · 未公開の仲間X1・X2・X3（シルエット）は3軸の持ち主
- 問い：**正解がなく報酬だけを受け取っても、道を学べるだろうか？**

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 実験の世界

| 項目 | 値 |
|---|---|
| 空間 | 7 × 7 × 7の格子点343か所。X1 = x、X2 = y（高さ）、X3 = z |
| 出発 · ハチミツ | (0, 0, 0) → (6, 6, 6)、最短18歩 |
| 行動 | x・y・zの方向に±1（6種類）、壁にぶつかればその場にとどまる |
| 報酬 | ハチミツ +1（終わり）· クモの巣 −1（終わり）· 1歩 −0.01 |
| クモの巣 | x = 3の面全体、穴ひとつ (3, 5, 1) |
| 学習 | 表形式Q学習、α 0.5 · γ 0.95、600回、シード0〜4 |

## 最初の実行結果（5シードの平均、`tools/experiment.py`）

| 何 | 値 |
|---|---|
| ランダムな飛行 | 平均35.9歩で終わり、200回中ハチミツ到達0%、クモの巣に引っかかる100% |
| Q学習後（ε 0） | 平均 **18.0歩**（最短と同じ）、成功 **100%** |
| 直近20回の成功率が初めて90%を超えた回 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2回** |
| εごとの最後100回の平均累積報酬（学習中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 2つの「もし」（6番目のパート「探索」）

**「もし」A — ハチミツがひとつだけの世界**（上の表）。Qを0から開始すると、1歩ごとに−0.01のため、まだ行っていない道（0）が行った道より良く見え、ショウジョウバエは自然と動き回ります。そのため ε 0が最も良く、でたらめに動くεは学習中に点数を下げる代償になります。

**「もし」B — 出発から2歩の横 (1, 1, 0) に小さなハチミツ +0.2（着いたら終わり）**。大きなハチミツの値（約0.30）は小さなハチミツ（約0.18）より大きいのですが、小さなハチミツを先に味わったショウジョウバエはそこに留まってしまいます。

| ショウジョウバエ | Qの初期値 | ε | 学習後に大きなハチミツへ行く割合 | 大きなハチミツを初めて見つけた回（シード0〜4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 見つからず |
| 普通 | 0 | 0.1 | 0% | 見つからず |
| 普通 | 0 | 0.5 | 0% | 見つからず |
| 好奇心 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均88.4） |

でたらめな動き（ε）だけでは、クモの巣の穴の向こうまで届きませんでした。「分からない場所には良いものがあるはず」と期待を高く始めたショウジョウバエ（楽観的初期値）だけが、大きなハチミツを見つけました。

## 要の数字

| 要の数字 | 画面の値 | 再現コードの元の値 |
|---|---|---|
| 歩数 · ランダム → 学習後（最短18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率90%を超えた学習の回 | **259回** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 「もし」B · 大きなハチミツへ行く割合、普通 → 好奇心のあるショウジョウバエ | **0% → 100%** | 0.0 → 1.0 |

その他：ハチミツを初めて味わった回 108 · 137 · 142 · 125 · 138 → 平均130 · 学習後の場所の価値V 出発 0.302 · クモの巣の穴 0.596

## パート（0番のマンガ + 10個、セリフ41個 + マンガ4）

| # | パート | 場面 |
|---|---|---|
| 0 | マンガで見る状況 | マンガ4コマ（博士がハチミツを隠す → クモの巣に引っかかるショウジョウバエ → 空のそろばん → 座標格子） |
| 1 | 導入：正解の代わりにハチミツ | **3D** 最初の飛行（灰色、クモの巣）→ 学習後の飛行（金色、18歩） |
| 2 | 状態空間と報酬 | **3D** 3軸 = 位置、行動6方向、報酬、Q表2,058個 |
| 3 | エピソードと累積報酬 | **3D** ランダムな飛行5回 + 割引率γの曲線 |
| 4 | 価値V：色の雲 | **3D** 343か所を価値で塗った雲 |
| 5 | Q学習：矢印の畑 | **3D** 学習0〜600回のスナップショットの最善行動の矢印 |
| 6 | 探索：2つの「もし」 | 「もし」Aのεの棒 + **3D** 「もし」B 小さなハチミツにとどまった軌跡 vs 好奇心のあるショウジョウバエ |
| 7 | ちゃんと学べたかな？ | 歩数・ハチミツ到達割合の学習曲線 |
| 8 | 年表 | ベルマン1957 · サットン1988 · ワトキンス1989 · ワトキンス・ダヤン1992 · サットン・バルトー1998 |
| 9 | コードと結果 | 結果表、行ごとにコードを強調 |
| 10 | まとめと代償 | 最初 と 学習後 を並べる、代償、クリアのイベント |

## 作り直す

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

表紙・マンガ4コマ・「もし」カード3枚・サムネイルはGenspark 16ビットのピクセルアートです（2026-11-29、指示文 `docs/genspark_prompts.md`、キャラクターの正本 `docs/refs/`）。`cover.py` は絵があれば上書きしません。

## フォルダ

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出典

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 絵：キャラクターパック fruitfly-lab-expressions.

---
文 · 安相善（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi · EP.10 — shakar oʻrniga asal tomchisi

> Nazoratli oʻrganish (EP.07, javob bor) → nazoratsiz oʻrganish (EP.09, javob yoʻq) → **mustahkamlovchi oʻrganish (javob oʻrniga mukofot)**. Ari X1·X2·X3 uch oʻqli panjara fazosida uchadi va hech kim javobni aytmasa ham faqat mukofotlar bilan asal yoʻlini oʻrganadi.

- Sahifa: `index.html` (GitHub Pages, bitta fayl) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html
- Ishtirokchilar: yordamchi Haru · ari tadqiqotchisi (agent, oʻzi uchib xato-tuzatish orqali oʻrganadi) · AbaBot (Q-jadval yozuvchisi) · doktor (komiks, asalni yashirgan tuzuvchi) · hali ochilmagan X1·X2·X3 (siluet) — uch oʻqning egalari
- Savol: **Javobsiz, faqat mukofot bilan ham yoʻlni oʻrganish mumkinmi?**

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki oʻng pastki 🌐 bannerdan tanlanadi. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tajriba dunyosi

| Element | Qiymat |
|---|---|
| Fazo | 7 × 7 × 7 panjara nuqtasi, 343 joy. X1 = x, X2 = y (balandlik), X3 = z |
| Boshlanish · asal | (0, 0, 0) → (6, 6, 6), eng qisqa 18 qadam |
| Harakat | x·y·z boʻylab ±1 (6 xil), devorga urilsa joyida qoladi |
| Mukofot | Asal +1 (tugash) · oʻrgimchak toʻri −1 (tugash) · bir qadam −0.01 |
| Oʻrgimchak toʻri | Butun x = 3 tekisligi, bitta teshik (3, 5, 1) |
| Oʻrganish | Jadval usulidagi Q-oʻrganish, α 0.5 · γ 0.95, 600 marta, urugʻ 0–4 |

## Birinchi ishga tushirish natijasi (besh urugʻ oʻrtachasi, `tools/experiment.py`)

| Nima | Qiymat |
|---|---|
| Tasodifiy uchish | Oʻrtacha 35.9 qadamda tugaydi, 200 tadan asal 0%, oʻrgimchak toʻriga ilinish 100% |
| Q-oʻrganishdan keyin (ε 0) | Oʻrtacha **18.0 qadam** (eng qisqa bilan teng), muvaffaqiyat **100%** |
| Oxirgi 20 uchishdagi muvaffaqiyat birinchi marta 90% dan oshgan uchish | 230 · 290 · 278 · 261 · 237 → oʻrtacha **259.2 marta** |
| ε boʻyicha oxirgi 100 ta oʻrtacha yigʻilgan mukofot (oʻrganish davomida) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Ikki «agar» (6-qism «tadqiqot»)

**Agar A — faqat bitta asal boʻlgan dunyo** (yuqoridagi jadval). Q ni 0 dan boshlasak, har qadamda −0.01 boʻlgani uchun hali bormagan yoʻl (0) bordan yaxshi koʻrinib, ari oʻzi aylanadi. Shuning uchun ε 0 eng yaxshi, tasodifiy harakat qilgan ε esa oʻrganish davomida ballni kamaytiradi.

**Agar B — boshlanishdan ikki qadam narida (1, 1, 0) kichik asal +0.2 (yetganda tugaydi)**. Katta asalning qiymati (taxminan 0.30) kichik asalnikidan (taxminan 0.18) katta, ammo kichik asalni birinchi tatigan ari oʻsha yerda qolib ketadi.

| Pashsha | Q boshlangʻich qiymati | ε | Oʻrganishdan keyin katta asalga borish ulushi | Katta asalni birinchi topgan uchish (urugʻ 0–4) |
|---|---|---|---|---|
| Oddiy | 0 | 0 | **0%** | Topilmadi |
| Oddiy | 0 | 0.1 | 0% | Topilmadi |
| Oddiy | 0 | 0.5 | 0% | Topilmadi |
| Qiziquvchan | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (oʻrtacha 88.4) |

Faqat tasodifiy harakat (ε) bilan oʻrgimchak toʻri teshigidan narigi tomonga yetib boʻlmadi. «Noma'lum joyda yaxshi narsa bor» deb boshlangʻich qiymatni yuqori qoʻygan ari (optimistik boshlangʻich qiymat) faqat katta asalni topdi.

## Asosiy raqamlar

| Asosiy raqamlar | Ekrandagi qiymat | Takrorlash kodidagi asl qiymat |
|---|---|---|
| Qadamlar soni · tasodifiy → oʻrganishdan keyin (eng qisqa 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| 90% dan oshgan oʻrganish uchishi | **259 marta** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Agar B · katta asalga borish ulushi, oddiy → qiziquvchan ari | **0% → 100%** | 0.0 → 1.0 |

Boshqa: asalni birinchi tatgan uchish 108 · 137 · 142 · 125 · 138 → oʻrtacha 130 · oʻrganishdan keyingi joy qiymati V: boshlanish 0.302 · oʻrgimchak toʻri teshigi 0.596

## Qismlar (0-komiks + 10 ta, replika 41 ta + komiks 4)

| # | Qism | Sahna |
|---|---|---|
| 0 | Komikslarda vaziyat | 4 komiks kadr (doktor asalni yashiradi → oʻrgimchak toʻriga ilingan ari → boʻsh hisobchot → koordinata panjarasi) |
| 1 | Kirish: javobsiz, asal bilan | **3D** Birinchi uchish (kulrang, oʻrgimchak toʻri) → oʻrganishdan keyingi uchish (oltin, 18 qadam) |
| 2 | Holat fazosi va mukofot | **3D** Uchta oʻq = joy, 6 ta harakat yoʻnalishi, mukofot, 2 058 ta Q-jadval raqami |
| 3 | Epizod va yigʻilgan mukofot | **3D** Beshta tasodifiy uchish + chegirma koeffitsienti γ egri chizigʻi |
| 4 | Qiymat V: rangli bulut | **3D** 343 joyni qiymat boʻyicha boʻyagan bulut |
| 5 | Q-oʻrganish: oʻqli dala | **3D** 0–600 marta oʻrganish suratlaridagi eng yaxshi harakat oʻqlari |
| 6 | Tadqiqot: ikki «agar» | Agar A ε ustunlari + **3D** agar B kichik asalda qolgan iz va qiziquvchan ari |
| 7 | Yaxshi oʻrgandimmi? | Qadamlar va asalga yetish ulushi egri chizigʻi |
| 8 | Xronologiya | Bellman 1957 · Sutton 1988 · Vatkins 1989 · Vatkins–Dayan 1992 · Sutton–Barto 1998 |
| 9 | Kod va natija | Natijalar jadvali, har qator kodi ajratib koʻrsatilgan |
| 10 | Xulosa va narx | Birinchi va oʻrganishdan keyingi uchish yonma-yon, narx, yakuniy hodisa |

## Qayta yaratish

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Muqova, 4 komiks kadr, 3 «agar» kartasi va miniatyura — Genspark 16-bit piksel rasmi (2026-11-29, buyruq `docs/genspark_prompts.md`, belgi asl nusxalari `docs/refs/`). `cover.py` rasm bor boʻlsa uni qayta yozmaydi.

## Papka

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Manba

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Rasmlar: belgilar toʻplami fruitfly-lab-expressions.

---
Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория ассистента Ха-ру · EP.10 — не эталон, а капля мёда

> Обучение с учителем (EP.07, есть ответы) → обучение без учителя (EP.09, ответов нет) → **обучение с подкреплением (вместо ответа — награда)**. Дрозофила летает по решётке трёх осей X1·X2·X3, и даже без подсказок ответов учится находить мёд только по наградам.

- Страница: `index.html` (GitHub Pages, один файл) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html
- Действующие лица: ассистент Ха-ру · дрозофила-исследователь (агент, учится методом проб и ошибок) · АбаБот (ведёт таблицу Q) · Доктор (комикс, спрятал мёд) · X1–X3 (ещё не открытые члены команды, хозяева трёх осей)
- Вопрос: **можно ли научиться находить путь, получая только награды, без правильных ответов?**

## Язык

Эта серия доступна на корейском оригинале и на шести других языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Если вы зашли по адресу перевода, страница открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` (или другой код).
- Файлы версий языков имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Экспериментальный мир

| Пункт | Значение |
|---|---|
| Пространство | Сетка 7 × 7 × 7 точек: 343 клетки. X1 = x, X2 = y (высота), X3 = z |
| Старт · мёд | (0, 0, 0) → (6, 6, 6), минимум 18 шагов |
| Действия | ±1 по осям x, y, z (6 вариантов), в стену — остаётся на месте |
| Награды | мёд +1 (конец) · паутина −1 (конец) · шаг −0.01 |
| Паутина | вся плоскость x = 3, одна дыра (3, 5, 1) |
| Обучение | Табличное Q-обучение, α 0.5 · γ 0.95, 600 эпизодов, сиды 0–4 |

## Первые результаты (среднее по 5 сидам, `tools/experiment.py`)

| Что | Значение |
|---|---|
| Полёт наугад | в среднем 35.9 шага до конца, из 200 полётов мёд 0%, паутина 100% |
| После обучения Q-обучения (ε 0) | в среднем **18.0 шагов** (как минимум), успех **100%** |
| Полёт, на котором успех за последние 20 полётов впервые превысил 90% | 230 · 290 · 278 · 261 · 237 → в среднем **259.2 полёта** |
| Средняя суммарная награда по ε за последние 100 полётов (при обучении) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Два «а что если» (часть 6 «Исследование»)

**Что если A — мир с одним мёдом** (таблица выше). Если Q стартует с 0, при шаге −0.01 непроверенный путь (0) кажется лучше пройденного, и дрозофила сама бродит. Поэтому ε 0 лучше всего, а случайные движения при ε — это потеря очков во время обучения.

**Что если B — маленький мёд +0.2 в двух шагах от старта (1, 1, 0), после него эпизод заканчивается**. Ценность большого мёда (около 0.30) выше маленького (около 0.18), но дрозофила, попробовавшая маленький мёд первой, остаётся рядом с ним.

| Дрозофила | Стартовое значение Q | ε | Доля движения к большому мёду после обучения | Полёт, на котором впервые найден большой мёд (сиды 0–4) |
|---|---|---|---|---|
| обычная | 0 | 0 | **0%** | не найден |
| обычная | 0 | 0.1 | 0% | не найден |
| обычная | 0 | 0.5 | 0% | не найден |
| любопытная | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (в среднем 88.4) |

Одних случайных движений (ε) не хватило, чтобы перелететь через дыру в паутине. Только дрозофила, которая начала с высоких ожиданий «в неизвестном есть что-то хорошее» (оптимистичная инициализация), нашла большой мёд.

## Ключевые числа

| Ключевые числа | Значение на экране | Исходное значение кода |
|---|---|---|
| Число шагов · наугад → после обучения (минимум 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Полёт обучения, на котором успех впервые превысил 90% | **259** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Что если B · доля движения к большому мёду, обычная → любопытная дрозофила | **0% → 100%** | 0.0 → 1.0 |

Прочее: полёты, на которых впервые найден мёд — 108 · 137 · 142 · 125 · 138 → в среднем 130 · ценность клетки V после обучения: старт 0.302 · клетка у дыры 0.596

## Части (часть 0 — комикс + 10 частей, 41 реплика + 4 кадра комикса)

| # | Часть | Сцена |
|---|---|---|
| 0 | Ситуация в комиксе | Комикс из 4 кадров (Доктор прячет мёд → дрозофила застряла в паутине → пустые счёты → координатная сетка) |
| 1 | Вступление: не эталон, а мёд | **3D** первый полёт (серый, паутина) → полёт после обучения (золотой, 18 шагов) |
| 2 | Пространство состояний и награды | **3D**: три оси = положение, шесть действий, награда, таблица Q из 2 058 чисел |
| 3 | Эпизоды и суммарная награда | **3D** пять полётов наугад + кривая коэффициента дисконтирования γ |
| 4 | Ценность V: облако цветов | **3D** 343 клетки, окрашенные ценностью |
| 5 | Q-обучение: поле стрелок | **3D** стрелки лучших действий на снимках обучения 0–600 полётов |
| 6 | Исследование: два «а что если» | Полоски ε для «что если A» + **3D** «что если B»: след застрявшей на маленьком мёде обычной дрозофилы и любопытной |
| 7 | Ты хорошо выучила? | Кривые обучения: число шагов и доля прилётов к мёду |
| 8 | Хронология | Беллман 1957 · Саттон 1988 · Уоткинс 1989 · Уоткинс и Даян 1992 · Саттон и Барто 1998 |
| 9 | Код и результаты | Таблица результатов, код подсвечен по строкам |
| 10 | Итоги и цена | Рядом первый полёт и полёт после обучения, цена, финишное событие |

## Как воссоздать

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Обложка, комикс из 4 кадров, 3 карточки «что если» и миниатюра — иллюстрации в 16-битном пиксель-арте от Genspark (2026-11-29, инструкции `docs/genspark_prompts.md`, эталон персонажей `docs/refs/`). `cover.py` не перезаписывает существующие изображения.

## Папка

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Источник

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Рисунки: набор персонажей fruitfly-lab-expressions.

---
Текст · Ан Сансун (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru · EP.10 — Không đáp án, chỉ một giọt mật ong

> Học có giám sát (EP.07, có đáp án) → Học không giám sát (EP.09, không đáp án) → **Học tăng cường (phần thưởng thay cho đáp án)**. Ruồi giấm bay trong không gian lưới ba trục X1·X2·X3, và dù không ai chỉ đáp án, nó vẫn học đường đến mật ong chỉ bằng phần thưởng.

- Trang: `index.html` (GitHub Pages, một tệp) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html
- Nhân vật: trợ lý Haru · ruồi giấm nghiên cứu viên (tác nhân, tự bay và thử sai) · AbaBot (ghi bảng Q) · Tiến sĩ (truyện tranh, người ra đề giấu mật ong) · các thành viên chưa công bố X1·X2·X3 (bóng) là chủ của ba trục
- Câu hỏi: **Chỉ nhận phần thưởng mà không có đáp án, có học được đường đi không?**

## Ngôn ngữ

Bộ này có bản gốc tiếng Hàn và sáu bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở ô 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Thế giới thí nghiệm

| Mục | Giá trị |
|---|---|
| Không gian | Lưới 7 × 7 × 7 gồm 343 điểm. X1 = x, X2 = y (độ cao), X3 = z |
| Xuất phát · mật ong | (0, 0, 0) → (6, 6, 6), ngắn nhất 18 bước |
| Hành động | ±1 theo hướng x·y·z (6 loại), đụng tường thì đứng yên |
| Phần thưởng | Mật ong +1 (kết thúc) · mạng nhện −1 (kết thúc) · mỗi bước −0.01 |
| Mạng nhện | Toàn bộ mặt phẳng x = 3, một lỗ duy nhất (3, 5, 1) |
| Học | Q-learning bảng, α 0.5 · γ 0.95, 600 lượt, seed 0~4 |

## Kết quả chạy đầu tiên (trung bình 5 seed, `tools/experiment.py`)

| Gì | Giá trị |
|---|---|
| Bay ngẫu nhiên | Trung bình 35.9 bước thì kết thúc, trong 200 lần mật ong đến 0%, vướng mạng nhện 100% |
| Sau học Q-learning (ε 0) | Trung bình **18.0 bước** (bằng mức ngắn nhất), thành công **100%** |
| Lần mà tỉ lệ thành công 20 lần gần nhất lần đầu vượt 90% | 230 · 290 · 278 · 261 · 237 → trung bình **259.2 lần** |
| Phần thưởng tích lũy trung bình 100 lần cuối theo ε (khi học) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Hai 'giả thiết' (phần 6 'Thăm dò')

**Giả thiết A — thế giới chỉ có một mật ong** (bảng trên). Khi bắt đầu Q từ 0, mỗi bước −0.01 nên đường chưa đi (0) trông tốt hơn đường đã đi, ruồi tự đi thăm dò. Vì vậy ε 0 tốt nhất, còn đi ngẫu nhiên theo ε là cái giá làm giảm điểm khi học.

**Giả thiết B — mật nhỏ +0.2 đặt cách xuất phát hai bước ở (1, 1, 0) (đến là kết thúc)**. Giá trị mật lớn (khoảng 0.30) lớn hơn mật nhỏ (khoảng 0.18), nhưng ruồi đã nếm mật nhỏ trước sẽ đứng lại đó.

| Ruồi giấm | Giá trị bắt đầu của Q | ε | Tỉ lệ đi đến mật lớn sau khi học | Lần đầu tìm thấy mật lớn (seed 0~4) |
|---|---|---|---|---|
| Thường | 0 | 0 | **0%** | Không tìm thấy |
| Thường | 0 | 0.1 | 0% | Không tìm thấy |
| Thường | 0 | 0.5 | 0% | Không tìm thấy |
| Tò mò | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (trung bình 88.4) |

Chỉ bằng di chuyển ngẫu nhiên (ε) thì không vượt được qua lỗ mạng nhện, chỉ có ruồi bắt đầu với kỳ vọng cao (khởi tạo lạc quan) "chỗ chưa biết chắc có thứ tốt" mới tìm được mật lớn.

## Con số cốt lõi

| Con số cốt lõi | Giá trị trên màn hình | Giá trị gốc của mã tái lập |
|---|---|---|
| Số bước · ngẫu nhiên → sau học (ngắn nhất 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Lần học mà tỉ lệ thành công vượt 90% | **259 lần** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Giả thiết B · tỉ lệ đi đến mật lớn, ruồi thường → ruồi tò mò | **0% → 100%** | 0.0 → 1.0 |

Khác: lần đầu nếm mật 108 · 137 · 142 · 125 · 138 → trung bình 130 · giá trị ô sau học V xuất phát 0.302 · lỗ mạng nhện 0.596

## Phần (truyện 0 + 10 phần, 41 câu thoại + truyện 4)

| # | Phần | Cảnh |
|---|---|---|
| 0 | Tình huống bằng truyện tranh | Truyện 4 khung (Tiến sĩ giấu mật → ruồi vướng mạng nhện → bảng tính trống → lưới tọa độ) |
| 1 | Mở đầu: không đáp án, chỉ mật ong | **3D** Lần bay đầu (xám, mạng nhện) → lần bay sau khi học (vàng, 18 bước) |
| 2 | Không gian trạng thái và phần thưởng | **3D** ba trục = vị trí, 6 hướng hành động, phần thưởng, bảng Q 2.058 ô |
| 3 | Tập và phần thưởng tích lũy | **3D** Năm lần bay ngẫu nhiên + đường cong chiết khấu γ |
| 4 | Giá trị V: đám mây màu | **3D** Đám mây tô 343 ô theo giá trị ô |
| 5 | Q-learning: bãi mũi tên | **3D** Mũi tên hành động tốt nhất ở ảnh chụp lần 0~600 |
| 6 | Thăm dò: hai giả thiết | Thanh ε giả thiết A + **3D** vệt ở mật nhỏ giả thiết B: ruồi thường so với ruồi tò mò |
| 7 | Đã học tốt chưa? | Đường cong học: số bước và tỉ lệ đến mật ong |
| 8 | Dòng thời gian | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins·Dayan 1992 · Sutton·Barto 1998 |
| 9 | Mã và kết quả | Bảng kết quả, làm sáng mã tương ứng từng dòng |
| 10 | Tổng kết và cái giá | Đặt cạnh nhau lần đầu và sau học, cái giá, sự kiện hoàn thành |

## Làm lại

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Bìa, truyện 4 khung, 3 thẻ giả thiết và ảnh thu nhỏ là tranh pixel 16-bit từ Genspark (2026-11-29, chỉ dẫn `docs/genspark_prompts.md`, bản chuẩn nhân vật `docs/refs/`). `cover.py` không ghi đè khi đã có tranh.

## Thư mục

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Nguồn

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Hình: bộ nhân vật fruitfly-lab-expressions.

---
Văn · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Yordamchi Haruning 3D laboratoriyasi · EP.10 — shakar oʻrniga asal tomchisi

> Nazoratli oʻrganish (EP.07, javob bor) → nazoratsiz oʻrganish (EP.09, javob yoʻq) → **mustahkamlovchi oʻrganish (javob oʻrniga mukofot)**. Ari X1·X2·X3 uch oʻqli panjara fazosida uchadi va hech kim javobni aytmasa ham faqat mukofotlar bilan asal yoʻlini oʻrganadi.

- Sahifa: `index.html` (GitHub Pages, bitta fayl) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html
- Ishtirokchilar: yordamchi Haru · ari tadqiqotchisi (agent, oʻzi uchib xato-tuzatish orqali oʻrganadi) · AbaBot (Q-jadval yozuvchisi) · doktor (komiks, asalni yashirgan tuzuvchi) · hali ochilmagan X1·X2·X3 (siluet) — uch oʻqning egalari
- Savol: **Javobsiz, faqat mukofot bilan ham yoʻlni oʻrganish mumkinmi?**

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki oʻng pastki 🌐 bannerdan tanlanadi. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tajriba dunyosi

| Element | Qiymat |
|---|---|
| Fazo | 7 × 7 × 7 panjara nuqtasi, 343 joy. X1 = x, X2 = y (balandlik), X3 = z |
| Boshlanish · asal | (0, 0, 0) → (6, 6, 6), eng qisqa 18 qadam |
| Harakat | x·y·z boʻylab ±1 (6 xil), devorga urilsa joyida qoladi |
| Mukofot | Asal +1 (tugash) · oʻrgimchak toʻri −1 (tugash) · bir qadam −0.01 |
| Oʻrgimchak toʻri | Butun x = 3 tekisligi, bitta teshik (3, 5, 1) |
| Oʻrganish | Jadval usulidagi Q-oʻrganish, α 0.5 · γ 0.95, 600 marta, urugʻ 0–4 |

## Birinchi ishga tushirish natijasi (besh urugʻ oʻrtachasi, `tools/experiment.py`)

| Nima | Qiymat |
|---|---|
| Tasodifiy uchish | Oʻrtacha 35.9 qadamda tugaydi, 200 tadan asal 0%, oʻrgimchak toʻriga ilinish 100% |
| Q-oʻrganishdan keyin (ε 0) | Oʻrtacha **18.0 qadam** (eng qisqa bilan teng), muvaffaqiyat **100%** |
| Oxirgi 20 uchishdagi muvaffaqiyat birinchi marta 90% dan oshgan uchish | 230 · 290 · 278 · 261 · 237 → oʻrtacha **259.2 marta** |
| ε boʻyicha oxirgi 100 ta oʻrtacha yigʻilgan mukofot (oʻrganish davomida) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Ikki «agar» (6-qism «tadqiqot»)

**Agar A — faqat bitta asal boʻlgan dunyo** (yuqoridagi jadval). Q ni 0 dan boshlasak, har qadamda −0.01 boʻlgani uchun hali bormagan yoʻl (0) bordan yaxshi koʻrinib, ari oʻzi aylanadi. Shuning uchun ε 0 eng yaxshi, tasodifiy harakat qilgan ε esa oʻrganish davomida ballni kamaytiradi.

**Agar B — boshlanishdan ikki qadam narida (1, 1, 0) kichik asal +0.2 (yetganda tugaydi)**. Katta asalning qiymati (taxminan 0.30) kichik asalnikidan (taxminan 0.18) katta, ammo kichik asalni birinchi tatigan ari oʻsha yerda qolib ketadi.

| Pashsha | Q boshlangʻich qiymati | ε | Oʻrganishdan keyin katta asalga borish ulushi | Katta asalni birinchi topgan uchish (urugʻ 0–4) |
|---|---|---|---|---|
| Oddiy | 0 | 0 | **0%** | Topilmadi |
| Oddiy | 0 | 0.1 | 0% | Topilmadi |
| Oddiy | 0 | 0.5 | 0% | Topilmadi |
| Qiziquvchan | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (oʻrtacha 88.4) |

Faqat tasodifiy harakat (ε) bilan oʻrgimchak toʻri teshigidan narigi tomonga yetib boʻlmadi. «Noma'lum joyda yaxshi narsa bor» deb boshlangʻich qiymatni yuqori qoʻygan ari (optimistik boshlangʻich qiymat) faqat katta asalni topdi.

## Asosiy raqamlar

| Asosiy raqamlar | Ekrandagi qiymat | Takrorlash kodidagi asl qiymat |
|---|---|---|
| Qadamlar soni · tasodifiy → oʻrganishdan keyin (eng qisqa 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| 90% dan oshgan oʻrganish uchishi | **259 marta** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Agar B · katta asalga borish ulushi, oddiy → qiziquvchan ari | **0% → 100%** | 0.0 → 1.0 |

Boshqa: asalni birinchi tatgan uchish 108 · 137 · 142 · 125 · 138 → oʻrtacha 130 · oʻrganishdan keyingi joy qiymati V: boshlanish 0.302 · oʻrgimchak toʻri teshigi 0.596

## Qismlar (0-komiks + 10 ta, replika 41 ta + komiks 4)

| # | Qism | Sahna |
|---|---|---|
| 0 | Komikslarda vaziyat | 4 komiks kadr (doktor asalni yashiradi → oʻrgimchak toʻriga ilingan ari → boʻsh hisobchot → koordinata panjarasi) |
| 1 | Kirish: javobsiz, asal bilan | **3D** Birinchi uchish (kulrang, oʻrgimchak toʻri) → oʻrganishdan keyingi uchish (oltin, 18 qadam) |
| 2 | Holat fazosi va mukofot | **3D** Uchta oʻq = joy, 6 ta harakat yoʻnalishi, mukofot, 2 058 ta Q-jadval raqami |
| 3 | Epizod va yigʻilgan mukofot | **3D** Beshta tasodifiy uchish + chegirma koeffitsienti γ egri chizigʻi |
| 4 | Qiymat V: rangli bulut | **3D** 343 joyni qiymat boʻyicha boʻyagan bulut |
| 5 | Q-oʻrganish: oʻqli dala | **3D** 0–600 marta oʻrganish suratlaridagi eng yaxshi harakat oʻqlari |
| 6 | Tadqiqot: ikki «agar» | Agar A ε ustunlari + **3D** agar B kichik asalda qolgan iz va qiziquvchan ari |
| 7 | Yaxshi oʻrgandimmi? | Qadamlar va asalga yetish ulushi egri chizigʻi |
| 8 | Xronologiya | Bellman 1957 · Sutton 1988 · Vatkins 1989 · Vatkins–Dayan 1992 · Sutton–Barto 1998 |
| 9 | Kod va natija | Natijalar jadvali, har qator kodi ajratib koʻrsatilgan |
| 10 | Xulosa va narx | Birinchi va oʻrganishdan keyingi uchish yonma-yon, narx, yakuniy hodisa |

## Qayta yaratish

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Muqova, 4 komiks kadr, 3 «agar» kartasi va miniatyura — Genspark 16-bit piksel rasmi (2026-11-29, buyruq `docs/genspark_prompts.md`, belgi asl nusxalari `docs/refs/`). `cover.py` rasm bor boʻlsa uni qayta yozmaydi.

## Papka

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Manba

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Rasmlar: belgilar toʻplami fruitfly-lab-expressions.

---
Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="en"></a>

# Assistant Haru's 3D Lab · EP.10 — A drop of honey instead of answers

> Supervised learning (EP.07, with answers) → unsupervised learning (EP.09, no answers) → **reinforcement learning (rewards instead of answers)**. A fruit fly flies through a grid space with three axes X1, X2, and X3, and learns the route to honey from rewards alone, even though no one tells it the answer.

- Page: `index.html` (GitHub Pages, one file) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html
- Cast: Assistant Haru · the Fruit Fly Researcher (agent, learns by trial and error from flying itself) · AbaBot (keeps the Q-table records) · the Doctor (comic, the quizmaster who hid the honey) · the unreleased family X1·X2·X3 (silhouettes), the owners of the three axes
- Question: **Can it learn the path from rewards alone, with no answers?**

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first visit the Korean page and your browser language is supported, it moves you to that language edition. If you open a translated URL, it opens as is.
- Add `?lang=en` or similar to the end of the address to open that language directly.
- Language edition files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Experiment world

| Item | Value |
|---|---|
| Space | 343 grid points in a 7 × 7 × 7 grid. X1 = x, X2 = y (height), X3 = z |
| Start · honey | (0, 0, 0) → (6, 6, 6), shortest 18 steps |
| Actions | ±1 along x, y, z (6 actions); bumping into a wall keeps it in place |
| Rewards | Honey +1 (end) · spider web −1 (end) · each step −0.01 |
| Spider web | The whole plane x = 3, with a single hole (3, 5, 1) |
| Learning | Tabular Q-learning, α 0.5 · γ 0.95, 600 episodes, seeds 0–4 |

## First run results (average of 5 seeds, `tools/experiment.py`)

| What | Value |
|---|---|
| Random flight | Ends in 35.9 steps on average; honey arrival 0% out of 200 flights; caught in the web 100% |
| Q-learning after learning (ε 0) | Averages **18.0 steps** (same as the shortest), success **100%** |
| The episode where the 20-episode success rate first passed 90% | 230 · 290 · 278 · 261 · 237 → average **259.2 episodes** |
| Average cumulative reward per ε over the last 100 episodes of learning | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Two "what-ifs" (part 6, "Exploration")

**What-if A — a world with only one honey** (table above). Starting Q at 0 with −0.01 per step makes unexplored paths (0) look better than paths already taken, so the fruit fly wanders on its own. That's why ε 0 works best, and random movement with a larger ε becomes a cost that lowers the score during learning.

**What-if B — a small honey +0.2 two steps beside the start at (1, 1, 0)** (reaching it ends the episode). The big honey's value (about 0.30) is larger than the small one's (about 0.18), but a fruit fly that tasted the small honey first stays there.

| Fruit Fly | Starting Q value | ε | Rate of going to the big honey after learning | Episode of first finding the big honey (seeds 0–4) |
|---|---|---|---|---|
| Ordinary | 0 | 0 | **0%** | Never found |
| Ordinary | 0 | 0.1 | 0% | Never found |
| Ordinary | 0 | 0.5 | 0% | Never found |
| Curious | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (average 88.4) |

Random movement (ε) alone never reached past the spider web hole; only the fruit fly that started with high hopes that "something good must be in unknown places" (optimistic initial values) found the big honey.

## Key numbers

| Key numbers | On screen | Original value from the reproduction code |
|---|---|---|
| Steps · random → after learning (shortest 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Learning episode where the success rate passed 90% | **259 episodes** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| What-if B · rate of going to big honey, ordinary → curious fruit fly | **0% → 100%** | 0.0 → 1.0 |

Others: episodes of first tasting the honey 108 · 137 · 142 · 125 · 138 → average 130 · value V after learning: start 0.302 · hole 0.596

## Parts (comic 0 + 10 more; 41 lines of dialogue + 4 comic panels)

| # | Part | Scene |
|---|---|---|
| 0 | The situation in comic form | Four comic panels (the Doctor hides the honey → the fruit fly caught in the web → a blank abacus → the coordinate grid) |
| 1 | Intro: honey instead of answers | **3D** First flight (gray, web) → flight after learning (gold, 18 steps) |
| 2 | State space and rewards | **3D** Three axes = position, six action directions, reward, 2,058 Q-table entries |
| 3 | Episodes and cumulative reward | **3D** Five random flights + discount factor γ curve |
| 4 | Value V: the color cloud | **3D** A cloud coloring the 343 positions by their values |
| 5 | Q-learning: the arrow field | **3D** Arrows of the best action across snapshots at 0–600 episodes |
| 6 | Exploration: two what-ifs | What-if A ε bars + **3D** trails of what-if B: stayed at the small honey vs curious fruit fly |
| 7 | Did it learn well? | Learning curves of step count and honey arrival rate |
| 8 | Timeline | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins & Dayan 1992 · Sutton & Barto 1998 |
| 9 | Code and results | Results table, with code highlighted per line |
| 10 | Summary and the price | First vs after learning side by side, the prices, clear event |

## Rebuilding

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

The cover, the 4 comic panels, the 3 what-if cards, and the thumbnail are 16-bit pixel art generated with Genspark (2026-11-29, prompts in `docs/genspark_prompts.md`, character reference in `docs/refs/`). `cover.py` does not overwrite existing images.

## Folder

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Sources

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Art: character pack fruitfly-lab-expressions.

---
Text · Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 助手小白的 3D 实验室 · EP.10 — 不给答案，只给一滴蜂蜜

> 监督学习（EP.07，有答案）→ 无监督学习（EP.09，无答案）→ **强化学习（用奖励代替答案）**。果蝇在 X1·X2·X3 三个轴的网格空间中飞行，即使没有人告诉答案，也只凭奖励学会去蜂蜜的路。

- 页面：`index.html`（GitHub Pages，单一文件）→ https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html
- 角色：助手小白 · 果蝇研究员（智能体，亲自飞行并试错）· 算盘宝（记录 Q 表）· 博士（漫画，藏蜂蜜的出题者）· 未公开的 X1·X2·X3（剪影）是三个轴的主人
- 问题：**即使只收到奖励而没有答案，也能学会路线吗？**

## 语言

本系列可以用韩语原版与 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址访问则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 实验世界

| 项目 | 数值 |
|---|---|
| 空间 | 7 × 7 × 7 格点 343 处。X1 = x，X2 = y（高度），X3 = z |
| 出发 · 蜂蜜 | (0, 0, 0) → (6, 6, 6)，最短 18 步 |
| 动作 | 沿 x·y·z 方向 ±1（6 种），撞墙则原地不动 |
| 奖励 | 蜂蜜 +1（结束）· 蛛网 −1（结束）· 每步 −0.01 |
| 蛛网 | 整个 x = 3 平面，只有一个孔洞 (3, 5, 1) |
| 学习 | 表格式 Q 学习，α 0.5 · γ 0.95，600 次，种子 0~4 |

## 首次运行结果（五个种子平均，`tools/experiment.py`）

| 项目 | 数值 |
|---|---|
| 随机飞行 | 平均 35.9 步结束，200 次中蜂蜜到达 0%，被蛛网粘住 100% |
| Q 学习后（ε 0） | 平均 **18.0 步**（与最短相同），成功率 **100%** |
| 最近 20 次成功率首次超过 90% 的回合 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2 次** |
| 各 ε 的最后 100 次平均累计奖励（学习中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 两个“如果”（第 6 段“探索”）

**如果 A — 只有一个蜂蜜的世界**（见上表）。Q 从 0 开始时，每步 −0.01，未去过的路（0）看起来比去过的路更好，因此果蝇会自然地四处探索。所以 ε 为 0 最好，随机移动的 ε 则成为学习中扣分的代价。

**如果 B — 在出发点两步远的 (1, 1, 0) 处放一个小蜂蜜 +0.2（到达即结束）**。大蜂蜜的价值（约 0.30）大于小蜂蜜（约 0.18），但先尝到小蜂蜜的果蝇会停在那里。

| 果蝇 | Q 初始值 | ε | 学习后前往大蜂蜜的比例 | 首次找到大蜂蜜的回合（种子 0~4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 未找到 |
| 普通 | 0 | 0.1 | 0% | 未找到 |
| 普通 | 0 | 0.5 | 0% | 未找到 |
| 好奇 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均 88.4） |

仅靠随机移动（ε）无法越过蛛网孔洞，只有“未知之处应该有好东西”而高估初始值（乐观初始化）的果蝇找到了大蜂蜜。

## 核心数字

| 核心数字 | 页面显示值 | 复现代码原始值 |
|---|---|---|
| 步数 · 随机 → 学习后（最短 18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率超过 90% 的学习回合 | **259 次** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 如果 B · 前往大蜂蜜的比例，普通 → 好奇的果蝇 | **0% → 100%** | 0.0 → 1.0 |

其他：首次尝到蜂蜜的回合 108 · 137 · 142 · 125 · 138 → 平均 130 · 学习后位置价值 V 出发 0.302 · 蛛网孔洞 0.596

## 段落（第 0 段漫画 + 10 段，台词 41 句 + 漫画 4 格）

| # | 段落 | 场景 |
|---|---|---|
| 0 | 漫画中的情况 | 漫画 4 格（博士藏蜂蜜 → 果蝇被蛛网粘住 → 空算盘 → 坐标网格） |
| 1 | 开场：不给答案，只给蜂蜜 | **3D** 最初的飞行（灰色，蛛网）→ 学习后的飞行（金色，18 步） |
| 2 | 状态空间与奖励 | **3D** 三个轴 = 位置，行动6个方向，奖励，Q表2,058个 |
| 3 | 回合与累计奖励 | **3D** 随机飞行五次 + 折扣率 γ 曲线 |
| 4 | 价值 V：彩色云 | **3D** 用位置价值为 343 处着色的云 |
| 5 | Q 学习：箭头田 | **3D** 学习 0~600 次快照中的最优动作箭头 |
| 6 | 探索：两个“如果” | 如果 A 的 ε 柱状图 + **3D** 如果 B 停留在小蜂蜜的轨迹 vs 好奇的果蝇 |
| 7 | 学得好吗？ | 步数与蜂蜜到达率学习曲线 |
| 8 | 年表 | 贝尔曼 1957 · 萨顿 1988 · 沃特金斯 1989 · 沃特金斯·达扬 1992 · 萨顿·巴托 1998 |
| 9 | 代码与结果 | 结果表，每行高亮对应代码 |
| 10 | 总结与代价 | 最初与学习后并列，代价，通关事件 |

## 重新制作

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

封面、漫画 4 格、如果卡片 3 张与缩略图为 Genspark 16 位像素画（2026-11-29，提示词 `docs/genspark_prompts.md`，角色原版 `docs/refs/`）。`cover.py` 在已有图片时不会覆盖。

## 文件夹

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出处

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 图：角色包 fruitfly-lab-expressions。

---
文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 · EP.10 — 正解の代わりにハチミツひと滴

> 教師あり学習（EP.07、正解あり）→ 教師なし学習（EP.09、正解なし）→ **強化学習（正解の代わりに報酬）**。ショウジョウバエがX1・X2・X3の3軸の格子空間を飛び、誰も正解を教えなくても、報酬だけでハチミツへの道を学びます。

- ページ：`index.html`（GitHub Pages、1ファイル） → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html
- 登場人物：助手ハル · ショウジョウバエ研究員（エージェント、自ら飛んで試行錯誤） · アバボット（Q表の記録係） · 博士（マンガ、ハチミツを隠した出題者） · 未公開の仲間X1・X2・X3（シルエット）は3軸の持ち主
- 問い：**正解がなく報酬だけを受け取っても、道を学べるだろうか？**

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 実験の世界

| 項目 | 値 |
|---|---|
| 空間 | 7 × 7 × 7の格子点343か所。X1 = x、X2 = y（高さ）、X3 = z |
| 出発 · ハチミツ | (0, 0, 0) → (6, 6, 6)、最短18歩 |
| 行動 | x・y・zの方向に±1（6種類）、壁にぶつかればその場にとどまる |
| 報酬 | ハチミツ +1（終わり）· クモの巣 −1（終わり）· 1歩 −0.01 |
| クモの巣 | x = 3の面全体、穴ひとつ (3, 5, 1) |
| 学習 | 表形式Q学習、α 0.5 · γ 0.95、600回、シード0〜4 |

## 最初の実行結果（5シードの平均、`tools/experiment.py`）

| 何 | 値 |
|---|---|
| ランダムな飛行 | 平均35.9歩で終わり、200回中ハチミツ到達0%、クモの巣に引っかかる100% |
| Q学習後（ε 0） | 平均 **18.0歩**（最短と同じ）、成功 **100%** |
| 直近20回の成功率が初めて90%を超えた回 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2回** |
| εごとの最後100回の平均累積報酬（学習中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 2つの「もし」（6番目のパート「探索」）

**「もし」A — ハチミツがひとつだけの世界**（上の表）。Qを0から開始すると、1歩ごとに−0.01のため、まだ行っていない道（0）が行った道より良く見え、ショウジョウバエは自然と動き回ります。そのため ε 0が最も良く、でたらめに動くεは学習中に点数を下げる代償になります。

**「もし」B — 出発から2歩の横 (1, 1, 0) に小さなハチミツ +0.2（着いたら終わり）**。大きなハチミツの値（約0.30）は小さなハチミツ（約0.18）より大きいのですが、小さなハチミツを先に味わったショウジョウバエはそこに留まってしまいます。

| ショウジョウバエ | Qの初期値 | ε | 学習後に大きなハチミツへ行く割合 | 大きなハチミツを初めて見つけた回（シード0〜4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 見つからず |
| 普通 | 0 | 0.1 | 0% | 見つからず |
| 普通 | 0 | 0.5 | 0% | 見つからず |
| 好奇心 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均88.4） |

でたらめな動き（ε）だけでは、クモの巣の穴の向こうまで届きませんでした。「分からない場所には良いものがあるはず」と期待を高く始めたショウジョウバエ（楽観的初期値）だけが、大きなハチミツを見つけました。

## 要の数字

| 要の数字 | 画面の値 | 再現コードの元の値 |
|---|---|---|
| 歩数 · ランダム → 学習後（最短18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率90%を超えた学習の回 | **259回** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 「もし」B · 大きなハチミツへ行く割合、普通 → 好奇心のあるショウジョウバエ | **0% → 100%** | 0.0 → 1.0 |

その他：ハチミツを初めて味わった回 108 · 137 · 142 · 125 · 138 → 平均130 · 学習後の場所の価値V 出発 0.302 · クモの巣の穴 0.596

## パート（0番のマンガ + 10個、セリフ41個 + マンガ4）

| # | パート | 場面 |
|---|---|---|
| 0 | マンガで見る状況 | マンガ4コマ（博士がハチミツを隠す → クモの巣に引っかかるショウジョウバエ → 空のそろばん → 座標格子） |
| 1 | 導入：正解の代わりにハチミツ | **3D** 最初の飛行（灰色、クモの巣）→ 学習後の飛行（金色、18歩） |
| 2 | 状態空間と報酬 | **3D** 3軸 = 位置、行動6方向、報酬、Q表2,058個 |
| 3 | エピソードと累積報酬 | **3D** ランダムな飛行5回 + 割引率γの曲線 |
| 4 | 価値V：色の雲 | **3D** 343か所を価値で塗った雲 |
| 5 | Q学習：矢印の畑 | **3D** 学習0〜600回のスナップショットの最善行動の矢印 |
| 6 | 探索：2つの「もし」 | 「もし」Aのεの棒 + **3D** 「もし」B 小さなハチミツにとどまった軌跡 vs 好奇心のあるショウジョウバエ |
| 7 | ちゃんと学べたかな？ | 歩数・ハチミツ到達割合の学習曲線 |
| 8 | 年表 | ベルマン1957 · サットン1988 · ワトキンス1989 · ワトキンス・ダヤン1992 · サットン・バルトー1998 |
| 9 | コードと結果 | 結果表、行ごとにコードを強調 |
| 10 | まとめと代償 | 最初 と 学習後 を並べる、代償、クリアのイベント |

## 作り直す

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

表紙・マンガ4コマ・「もし」カード3枚・サムネイルはGenspark 16ビットのピクセルアートです（2026-11-29、指示文 `docs/genspark_prompts.md`、キャラクターの正本 `docs/refs/`）。`cover.py` は絵があれば上書きしません。

## フォルダ

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出典

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 絵：キャラクターパック fruitfly-lab-expressions.

---
文 · 安相善（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi · EP.10 — shakar oʻrniga asal tomchisi

> Nazoratli oʻrganish (EP.07, javob bor) → nazoratsiz oʻrganish (EP.09, javob yoʻq) → **mustahkamlovchi oʻrganish (javob oʻrniga mukofot)**. Ari X1·X2·X3 uch oʻqli panjara fazosida uchadi va hech kim javobni aytmasa ham faqat mukofotlar bilan asal yoʻlini oʻrganadi.

- Sahifa: `index.html` (GitHub Pages, bitta fayl) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html
- Ishtirokchilar: yordamchi Haru · ari tadqiqotchisi (agent, oʻzi uchib xato-tuzatish orqali oʻrganadi) · AbaBot (Q-jadval yozuvchisi) · doktor (komiks, asalni yashirgan tuzuvchi) · hali ochilmagan X1·X2·X3 (siluet) — uch oʻqning egalari
- Savol: **Javobsiz, faqat mukofot bilan ham yoʻlni oʻrganish mumkinmi?**

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki oʻng pastki 🌐 bannerdan tanlanadi. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tajriba dunyosi

| Element | Qiymat |
|---|---|
| Fazo | 7 × 7 × 7 panjara nuqtasi, 343 joy. X1 = x, X2 = y (balandlik), X3 = z |
| Boshlanish · asal | (0, 0, 0) → (6, 6, 6), eng qisqa 18 qadam |
| Harakat | x·y·z boʻylab ±1 (6 xil), devorga urilsa joyida qoladi |
| Mukofot | Asal +1 (tugash) · oʻrgimchak toʻri −1 (tugash) · bir qadam −0.01 |
| Oʻrgimchak toʻri | Butun x = 3 tekisligi, bitta teshik (3, 5, 1) |
| Oʻrganish | Jadval usulidagi Q-oʻrganish, α 0.5 · γ 0.95, 600 marta, urugʻ 0–4 |

## Birinchi ishga tushirish natijasi (besh urugʻ oʻrtachasi, `tools/experiment.py`)

| Nima | Qiymat |
|---|---|
| Tasodifiy uchish | Oʻrtacha 35.9 qadamda tugaydi, 200 tadan asal 0%, oʻrgimchak toʻriga ilinish 100% |
| Q-oʻrganishdan keyin (ε 0) | Oʻrtacha **18.0 qadam** (eng qisqa bilan teng), muvaffaqiyat **100%** |
| Oxirgi 20 uchishdagi muvaffaqiyat birinchi marta 90% dan oshgan uchish | 230 · 290 · 278 · 261 · 237 → oʻrtacha **259.2 marta** |
| ε boʻyicha oxirgi 100 ta oʻrtacha yigʻilgan mukofot (oʻrganish davomida) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Ikki «agar» (6-qism «tadqiqot»)

**Agar A — faqat bitta asal boʻlgan dunyo** (yuqoridagi jadval). Q ni 0 dan boshlasak, har qadamda −0.01 boʻlgani uchun hali bormagan yoʻl (0) bordan yaxshi koʻrinib, ari oʻzi aylanadi. Shuning uchun ε 0 eng yaxshi, tasodifiy harakat qilgan ε esa oʻrganish davomida ballni kamaytiradi.

**Agar B — boshlanishdan ikki qadam narida (1, 1, 0) kichik asal +0.2 (yetganda tugaydi)**. Katta asalning qiymati (taxminan 0.30) kichik asalnikidan (taxminan 0.18) katta, ammo kichik asalni birinchi tatigan ari oʻsha yerda qolib ketadi.

| Pashsha | Q boshlangʻich qiymati | ε | Oʻrganishdan keyin katta asalga borish ulushi | Katta asalni birinchi topgan uchish (urugʻ 0–4) |
|---|---|---|---|---|
| Oddiy | 0 | 0 | **0%** | Topilmadi |
| Oddiy | 0 | 0.1 | 0% | Topilmadi |
| Oddiy | 0 | 0.5 | 0% | Topilmadi |
| Qiziquvchan | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (oʻrtacha 88.4) |

Faqat tasodifiy harakat (ε) bilan oʻrgimchak toʻri teshigidan narigi tomonga yetib boʻlmadi. «Noma'lum joyda yaxshi narsa bor» deb boshlangʻich qiymatni yuqori qoʻygan ari (optimistik boshlangʻich qiymat) faqat katta asalni topdi.

## Asosiy raqamlar

| Asosiy raqamlar | Ekrandagi qiymat | Takrorlash kodidagi asl qiymat |
|---|---|---|
| Qadamlar soni · tasodifiy → oʻrganishdan keyin (eng qisqa 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| 90% dan oshgan oʻrganish uchishi | **259 marta** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Agar B · katta asalga borish ulushi, oddiy → qiziquvchan ari | **0% → 100%** | 0.0 → 1.0 |

Boshqa: asalni birinchi tatgan uchish 108 · 137 · 142 · 125 · 138 → oʻrtacha 130 · oʻrganishdan keyingi joy qiymati V: boshlanish 0.302 · oʻrgimchak toʻri teshigi 0.596

## Qismlar (0-komiks + 10 ta, replika 41 ta + komiks 4)

| # | Qism | Sahna |
|---|---|---|
| 0 | Komikslarda vaziyat | 4 komiks kadr (doktor asalni yashiradi → oʻrgimchak toʻriga ilingan ari → boʻsh hisobchot → koordinata panjarasi) |
| 1 | Kirish: javobsiz, asal bilan | **3D** Birinchi uchish (kulrang, oʻrgimchak toʻri) → oʻrganishdan keyingi uchish (oltin, 18 qadam) |
| 2 | Holat fazosi va mukofot | **3D** Uchta oʻq = joy, 6 ta harakat yoʻnalishi, mukofot, 2 058 ta Q-jadval raqami |
| 3 | Epizod va yigʻilgan mukofot | **3D** Beshta tasodifiy uchish + chegirma koeffitsienti γ egri chizigʻi |
| 4 | Qiymat V: rangli bulut | **3D** 343 joyni qiymat boʻyicha boʻyagan bulut |
| 5 | Q-oʻrganish: oʻqli dala | **3D** 0–600 marta oʻrganish suratlaridagi eng yaxshi harakat oʻqlari |
| 6 | Tadqiqot: ikki «agar» | Agar A ε ustunlari + **3D** agar B kichik asalda qolgan iz va qiziquvchan ari |
| 7 | Yaxshi oʻrgandimmi? | Qadamlar va asalga yetish ulushi egri chizigʻi |
| 8 | Xronologiya | Bellman 1957 · Sutton 1988 · Vatkins 1989 · Vatkins–Dayan 1992 · Sutton–Barto 1998 |
| 9 | Kod va natija | Natijalar jadvali, har qator kodi ajratib koʻrsatilgan |
| 10 | Xulosa va narx | Birinchi va oʻrganishdan keyingi uchish yonma-yon, narx, yakuniy hodisa |

## Qayta yaratish

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Muqova, 4 komiks kadr, 3 «agar» kartasi va miniatyura — Genspark 16-bit piksel rasmi (2026-11-29, buyruq `docs/genspark_prompts.md`, belgi asl nusxalari `docs/refs/`). `cover.py` rasm bor boʻlsa uni qayta yozmaydi.

## Papka

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Manba

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Rasmlar: belgilar toʻplami fruitfly-lab-expressions.

---
Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория ассистента Ха-ру · EP.10 — не эталон, а капля мёда

> Обучение с учителем (EP.07, есть ответы) → обучение без учителя (EP.09, ответов нет) → **обучение с подкреплением (вместо ответа — награда)**. Дрозофила летает по решётке трёх осей X1·X2·X3, и даже без подсказок ответов учится находить мёд только по наградам.

- Страница: `index.html` (GitHub Pages, один файл) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html
- Действующие лица: ассистент Ха-ру · дрозофила-исследователь (агент, учится методом проб и ошибок) · АбаБот (ведёт таблицу Q) · Доктор (комикс, спрятал мёд) · X1–X3 (ещё не открытые члены команды, хозяева трёх осей)
- Вопрос: **можно ли научиться находить путь, получая только награды, без правильных ответов?**

## Язык

Эта серия доступна на корейском оригинале и на шести других языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Если вы зашли по адресу перевода, страница открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` (или другой код).
- Файлы версий языков имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Экспериментальный мир

| Пункт | Значение |
|---|---|
| Пространство | Сетка 7 × 7 × 7 точек: 343 клетки. X1 = x, X2 = y (высота), X3 = z |
| Старт · мёд | (0, 0, 0) → (6, 6, 6), минимум 18 шагов |
| Действия | ±1 по осям x, y, z (6 вариантов), в стену — остаётся на месте |
| Награды | мёд +1 (конец) · паутина −1 (конец) · шаг −0.01 |
| Паутина | вся плоскость x = 3, одна дыра (3, 5, 1) |
| Обучение | Табличное Q-обучение, α 0.5 · γ 0.95, 600 эпизодов, сиды 0–4 |

## Первые результаты (среднее по 5 сидам, `tools/experiment.py`)

| Что | Значение |
|---|---|
| Полёт наугад | в среднем 35.9 шага до конца, из 200 полётов мёд 0%, паутина 100% |
| После обучения Q-обучения (ε 0) | в среднем **18.0 шагов** (как минимум), успех **100%** |
| Полёт, на котором успех за последние 20 полётов впервые превысил 90% | 230 · 290 · 278 · 261 · 237 → в среднем **259.2 полёта** |
| Средняя суммарная награда по ε за последние 100 полётов (при обучении) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Два «а что если» (часть 6 «Исследование»)

**Что если A — мир с одним мёдом** (таблица выше). Если Q стартует с 0, при шаге −0.01 непроверенный путь (0) кажется лучше пройденного, и дрозофила сама бродит. Поэтому ε 0 лучше всего, а случайные движения при ε — это потеря очков во время обучения.

**Что если B — маленький мёд +0.2 в двух шагах от старта (1, 1, 0), после него эпизод заканчивается**. Ценность большого мёда (около 0.30) выше маленького (около 0.18), но дрозофила, попробовавшая маленький мёд первой, остаётся рядом с ним.

| Дрозофила | Стартовое значение Q | ε | Доля движения к большому мёду после обучения | Полёт, на котором впервые найден большой мёд (сиды 0–4) |
|---|---|---|---|---|
| обычная | 0 | 0 | **0%** | не найден |
| обычная | 0 | 0.1 | 0% | не найден |
| обычная | 0 | 0.5 | 0% | не найден |
| любопытная | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (в среднем 88.4) |

Одних случайных движений (ε) не хватило, чтобы перелететь через дыру в паутине. Только дрозофила, которая начала с высоких ожиданий «в неизвестном есть что-то хорошее» (оптимистичная инициализация), нашла большой мёд.

## Ключевые числа

| Ключевые числа | Значение на экране | Исходное значение кода |
|---|---|---|
| Число шагов · наугад → после обучения (минимум 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Полёт обучения, на котором успех впервые превысил 90% | **259** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Что если B · доля движения к большому мёду, обычная → любопытная дрозофила | **0% → 100%** | 0.0 → 1.0 |

Прочее: полёты, на которых впервые найден мёд — 108 · 137 · 142 · 125 · 138 → в среднем 130 · ценность клетки V после обучения: старт 0.302 · клетка у дыры 0.596

## Части (часть 0 — комикс + 10 частей, 41 реплика + 4 кадра комикса)

| # | Часть | Сцена |
|---|---|---|
| 0 | Ситуация в комиксе | Комикс из 4 кадров (Доктор прячет мёд → дрозофила застряла в паутине → пустые счёты → координатная сетка) |
| 1 | Вступление: не эталон, а мёд | **3D** первый полёт (серый, паутина) → полёт после обучения (золотой, 18 шагов) |
| 2 | Пространство состояний и награды | **3D**: три оси = положение, шесть действий, награда, таблица Q из 2 058 чисел |
| 3 | Эпизоды и суммарная награда | **3D** пять полётов наугад + кривая коэффициента дисконтирования γ |
| 4 | Ценность V: облако цветов | **3D** 343 клетки, окрашенные ценностью |
| 5 | Q-обучение: поле стрелок | **3D** стрелки лучших действий на снимках обучения 0–600 полётов |
| 6 | Исследование: два «а что если» | Полоски ε для «что если A» + **3D** «что если B»: след застрявшей на маленьком мёде обычной дрозофилы и любопытной |
| 7 | Ты хорошо выучила? | Кривые обучения: число шагов и доля прилётов к мёду |
| 8 | Хронология | Беллман 1957 · Саттон 1988 · Уоткинс 1989 · Уоткинс и Даян 1992 · Саттон и Барто 1998 |
| 9 | Код и результаты | Таблица результатов, код подсвечен по строкам |
| 10 | Итоги и цена | Рядом первый полёт и полёт после обучения, цена, финишное событие |

## Как воссоздать

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Обложка, комикс из 4 кадров, 3 карточки «что если» и миниатюра — иллюстрации в 16-битном пиксель-арте от Genspark (2026-11-29, инструкции `docs/genspark_prompts.md`, эталон персонажей `docs/refs/`). `cover.py` не перезаписывает существующие изображения.

## Папка

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Источник

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Рисунки: набор персонажей fruitfly-lab-expressions.

---
Текст · Ан Сансун (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru · EP.10 — Không đáp án, chỉ một giọt mật ong

> Học có giám sát (EP.07, có đáp án) → Học không giám sát (EP.09, không đáp án) → **Học tăng cường (phần thưởng thay cho đáp án)**. Ruồi giấm bay trong không gian lưới ba trục X1·X2·X3, và dù không ai chỉ đáp án, nó vẫn học đường đến mật ong chỉ bằng phần thưởng.

- Trang: `index.html` (GitHub Pages, một tệp) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html
- Nhân vật: trợ lý Haru · ruồi giấm nghiên cứu viên (tác nhân, tự bay và thử sai) · AbaBot (ghi bảng Q) · Tiến sĩ (truyện tranh, người ra đề giấu mật ong) · các thành viên chưa công bố X1·X2·X3 (bóng) là chủ của ba trục
- Câu hỏi: **Chỉ nhận phần thưởng mà không có đáp án, có học được đường đi không?**

## Ngôn ngữ

Bộ này có bản gốc tiếng Hàn và sáu bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở ô 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Thế giới thí nghiệm

| Mục | Giá trị |
|---|---|
| Không gian | Lưới 7 × 7 × 7 gồm 343 điểm. X1 = x, X2 = y (độ cao), X3 = z |
| Xuất phát · mật ong | (0, 0, 0) → (6, 6, 6), ngắn nhất 18 bước |
| Hành động | ±1 theo hướng x·y·z (6 loại), đụng tường thì đứng yên |
| Phần thưởng | Mật ong +1 (kết thúc) · mạng nhện −1 (kết thúc) · mỗi bước −0.01 |
| Mạng nhện | Toàn bộ mặt phẳng x = 3, một lỗ duy nhất (3, 5, 1) |
| Học | Q-learning bảng, α 0.5 · γ 0.95, 600 lượt, seed 0~4 |

## Kết quả chạy đầu tiên (trung bình 5 seed, `tools/experiment.py`)

| Gì | Giá trị |
|---|---|
| Bay ngẫu nhiên | Trung bình 35.9 bước thì kết thúc, trong 200 lần mật ong đến 0%, vướng mạng nhện 100% |
| Sau học Q-learning (ε 0) | Trung bình **18.0 bước** (bằng mức ngắn nhất), thành công **100%** |
| Lần mà tỉ lệ thành công 20 lần gần nhất lần đầu vượt 90% | 230 · 290 · 278 · 261 · 237 → trung bình **259.2 lần** |
| Phần thưởng tích lũy trung bình 100 lần cuối theo ε (khi học) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Hai 'giả thiết' (phần 6 'Thăm dò')

**Giả thiết A — thế giới chỉ có một mật ong** (bảng trên). Khi bắt đầu Q từ 0, mỗi bước −0.01 nên đường chưa đi (0) trông tốt hơn đường đã đi, ruồi tự đi thăm dò. Vì vậy ε 0 tốt nhất, còn đi ngẫu nhiên theo ε là cái giá làm giảm điểm khi học.

**Giả thiết B — mật nhỏ +0.2 đặt cách xuất phát hai bước ở (1, 1, 0) (đến là kết thúc)**. Giá trị mật lớn (khoảng 0.30) lớn hơn mật nhỏ (khoảng 0.18), nhưng ruồi đã nếm mật nhỏ trước sẽ đứng lại đó.

| Ruồi giấm | Giá trị bắt đầu của Q | ε | Tỉ lệ đi đến mật lớn sau khi học | Lần đầu tìm thấy mật lớn (seed 0~4) |
|---|---|---|---|---|
| Thường | 0 | 0 | **0%** | Không tìm thấy |
| Thường | 0 | 0.1 | 0% | Không tìm thấy |
| Thường | 0 | 0.5 | 0% | Không tìm thấy |
| Tò mò | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (trung bình 88.4) |

Chỉ bằng di chuyển ngẫu nhiên (ε) thì không vượt được qua lỗ mạng nhện, chỉ có ruồi bắt đầu với kỳ vọng cao (khởi tạo lạc quan) "chỗ chưa biết chắc có thứ tốt" mới tìm được mật lớn.

## Con số cốt lõi

| Con số cốt lõi | Giá trị trên màn hình | Giá trị gốc của mã tái lập |
|---|---|---|
| Số bước · ngẫu nhiên → sau học (ngắn nhất 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Lần học mà tỉ lệ thành công vượt 90% | **259 lần** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Giả thiết B · tỉ lệ đi đến mật lớn, ruồi thường → ruồi tò mò | **0% → 100%** | 0.0 → 1.0 |

Khác: lần đầu nếm mật 108 · 137 · 142 · 125 · 138 → trung bình 130 · giá trị ô sau học V xuất phát 0.302 · lỗ mạng nhện 0.596

## Phần (truyện 0 + 10 phần, 41 câu thoại + truyện 4)

| # | Phần | Cảnh |
|---|---|---|
| 0 | Tình huống bằng truyện tranh | Truyện 4 khung (Tiến sĩ giấu mật → ruồi vướng mạng nhện → bảng tính trống → lưới tọa độ) |
| 1 | Mở đầu: không đáp án, chỉ mật ong | **3D** Lần bay đầu (xám, mạng nhện) → lần bay sau khi học (vàng, 18 bước) |
| 2 | Không gian trạng thái và phần thưởng | **3D** ba trục = vị trí, 6 hướng hành động, phần thưởng, bảng Q 2.058 ô |
| 3 | Tập và phần thưởng tích lũy | **3D** Năm lần bay ngẫu nhiên + đường cong chiết khấu γ |
| 4 | Giá trị V: đám mây màu | **3D** Đám mây tô 343 ô theo giá trị ô |
| 5 | Q-learning: bãi mũi tên | **3D** Mũi tên hành động tốt nhất ở ảnh chụp lần 0~600 |
| 6 | Thăm dò: hai giả thiết | Thanh ε giả thiết A + **3D** vệt ở mật nhỏ giả thiết B: ruồi thường so với ruồi tò mò |
| 7 | Đã học tốt chưa? | Đường cong học: số bước và tỉ lệ đến mật ong |
| 8 | Dòng thời gian | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins·Dayan 1992 · Sutton·Barto 1998 |
| 9 | Mã và kết quả | Bảng kết quả, làm sáng mã tương ứng từng dòng |
| 10 | Tổng kết và cái giá | Đặt cạnh nhau lần đầu và sau học, cái giá, sự kiện hoàn thành |

## Làm lại

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Bìa, truyện 4 khung, 3 thẻ giả thiết và ảnh thu nhỏ là tranh pixel 16-bit từ Genspark (2026-11-29, chỉ dẫn `docs/genspark_prompts.md`, bản chuẩn nhân vật `docs/refs/`). `cover.py` không ghi đè khi đã có tranh.

## Thư mục

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Nguồn

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Hình: bộ nhân vật fruitfly-lab-expressions.

---
Văn · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Трёхмерная лаборатория ассистента Ха-ру · EP.10 — не эталон, а капля мёда

> Обучение с учителем (EP.07, есть ответы) → обучение без учителя (EP.09, ответов нет) → **обучение с подкреплением (вместо ответа — награда)**. Дрозофила летает по решётке трёх осей X1·X2·X3, и даже без подсказок ответов учится находить мёд только по наградам.

- Страница: `index.html` (GitHub Pages, один файл) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html
- Действующие лица: ассистент Ха-ру · дрозофила-исследователь (агент, учится методом проб и ошибок) · АбаБот (ведёт таблицу Q) · Доктор (комикс, спрятал мёд) · X1–X3 (ещё не открытые члены команды, хозяева трёх осей)
- Вопрос: **можно ли научиться находить путь, получая только награды, без правильных ответов?**

## Язык

Эта серия доступна на корейском оригинале и на шести других языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Если вы зашли по адресу перевода, страница открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` (или другой код).
- Файлы версий языков имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Экспериментальный мир

| Пункт | Значение |
|---|---|
| Пространство | Сетка 7 × 7 × 7 точек: 343 клетки. X1 = x, X2 = y (высота), X3 = z |
| Старт · мёд | (0, 0, 0) → (6, 6, 6), минимум 18 шагов |
| Действия | ±1 по осям x, y, z (6 вариантов), в стену — остаётся на месте |
| Награды | мёд +1 (конец) · паутина −1 (конец) · шаг −0.01 |
| Паутина | вся плоскость x = 3, одна дыра (3, 5, 1) |
| Обучение | Табличное Q-обучение, α 0.5 · γ 0.95, 600 эпизодов, сиды 0–4 |

## Первые результаты (среднее по 5 сидам, `tools/experiment.py`)

| Что | Значение |
|---|---|
| Полёт наугад | в среднем 35.9 шага до конца, из 200 полётов мёд 0%, паутина 100% |
| После обучения Q-обучения (ε 0) | в среднем **18.0 шагов** (как минимум), успех **100%** |
| Полёт, на котором успех за последние 20 полётов впервые превысил 90% | 230 · 290 · 278 · 261 · 237 → в среднем **259.2 полёта** |
| Средняя суммарная награда по ε за последние 100 полётов (при обучении) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Два «а что если» (часть 6 «Исследование»)

**Что если A — мир с одним мёдом** (таблица выше). Если Q стартует с 0, при шаге −0.01 непроверенный путь (0) кажется лучше пройденного, и дрозофила сама бродит. Поэтому ε 0 лучше всего, а случайные движения при ε — это потеря очков во время обучения.

**Что если B — маленький мёд +0.2 в двух шагах от старта (1, 1, 0), после него эпизод заканчивается**. Ценность большого мёда (около 0.30) выше маленького (около 0.18), но дрозофила, попробовавшая маленький мёд первой, остаётся рядом с ним.

| Дрозофила | Стартовое значение Q | ε | Доля движения к большому мёду после обучения | Полёт, на котором впервые найден большой мёд (сиды 0–4) |
|---|---|---|---|---|
| обычная | 0 | 0 | **0%** | не найден |
| обычная | 0 | 0.1 | 0% | не найден |
| обычная | 0 | 0.5 | 0% | не найден |
| любопытная | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (в среднем 88.4) |

Одних случайных движений (ε) не хватило, чтобы перелететь через дыру в паутине. Только дрозофила, которая начала с высоких ожиданий «в неизвестном есть что-то хорошее» (оптимистичная инициализация), нашла большой мёд.

## Ключевые числа

| Ключевые числа | Значение на экране | Исходное значение кода |
|---|---|---|
| Число шагов · наугад → после обучения (минимум 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Полёт обучения, на котором успех впервые превысил 90% | **259** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Что если B · доля движения к большому мёду, обычная → любопытная дрозофила | **0% → 100%** | 0.0 → 1.0 |

Прочее: полёты, на которых впервые найден мёд — 108 · 137 · 142 · 125 · 138 → в среднем 130 · ценность клетки V после обучения: старт 0.302 · клетка у дыры 0.596

## Части (часть 0 — комикс + 10 частей, 41 реплика + 4 кадра комикса)

| # | Часть | Сцена |
|---|---|---|
| 0 | Ситуация в комиксе | Комикс из 4 кадров (Доктор прячет мёд → дрозофила застряла в паутине → пустые счёты → координатная сетка) |
| 1 | Вступление: не эталон, а мёд | **3D** первый полёт (серый, паутина) → полёт после обучения (золотой, 18 шагов) |
| 2 | Пространство состояний и награды | **3D**: три оси = положение, шесть действий, награда, таблица Q из 2 058 чисел |
| 3 | Эпизоды и суммарная награда | **3D** пять полётов наугад + кривая коэффициента дисконтирования γ |
| 4 | Ценность V: облако цветов | **3D** 343 клетки, окрашенные ценностью |
| 5 | Q-обучение: поле стрелок | **3D** стрелки лучших действий на снимках обучения 0–600 полётов |
| 6 | Исследование: два «а что если» | Полоски ε для «что если A» + **3D** «что если B»: след застрявшей на маленьком мёде обычной дрозофилы и любопытной |
| 7 | Ты хорошо выучила? | Кривые обучения: число шагов и доля прилётов к мёду |
| 8 | Хронология | Беллман 1957 · Саттон 1988 · Уоткинс 1989 · Уоткинс и Даян 1992 · Саттон и Барто 1998 |
| 9 | Код и результаты | Таблица результатов, код подсвечен по строкам |
| 10 | Итоги и цена | Рядом первый полёт и полёт после обучения, цена, финишное событие |

## Как воссоздать

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Обложка, комикс из 4 кадров, 3 карточки «что если» и миниатюра — иллюстрации в 16-битном пиксель-арте от Genspark (2026-11-29, инструкции `docs/genspark_prompts.md`, эталон персонажей `docs/refs/`). `cover.py` не перезаписывает существующие изображения.

## Папка

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Источник

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Рисунки: набор персонажей fruitfly-lab-expressions.

---
Текст · Ан Сансун (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="en"></a>

# Assistant Haru's 3D Lab · EP.10 — A drop of honey instead of answers

> Supervised learning (EP.07, with answers) → unsupervised learning (EP.09, no answers) → **reinforcement learning (rewards instead of answers)**. A fruit fly flies through a grid space with three axes X1, X2, and X3, and learns the route to honey from rewards alone, even though no one tells it the answer.

- Page: `index.html` (GitHub Pages, one file) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html
- Cast: Assistant Haru · the Fruit Fly Researcher (agent, learns by trial and error from flying itself) · AbaBot (keeps the Q-table records) · the Doctor (comic, the quizmaster who hid the honey) · the unreleased family X1·X2·X3 (silhouettes), the owners of the three axes
- Question: **Can it learn the path from rewards alone, with no answers?**

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first visit the Korean page and your browser language is supported, it moves you to that language edition. If you open a translated URL, it opens as is.
- Add `?lang=en` or similar to the end of the address to open that language directly.
- Language edition files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Experiment world

| Item | Value |
|---|---|
| Space | 343 grid points in a 7 × 7 × 7 grid. X1 = x, X2 = y (height), X3 = z |
| Start · honey | (0, 0, 0) → (6, 6, 6), shortest 18 steps |
| Actions | ±1 along x, y, z (6 actions); bumping into a wall keeps it in place |
| Rewards | Honey +1 (end) · spider web −1 (end) · each step −0.01 |
| Spider web | The whole plane x = 3, with a single hole (3, 5, 1) |
| Learning | Tabular Q-learning, α 0.5 · γ 0.95, 600 episodes, seeds 0–4 |

## First run results (average of 5 seeds, `tools/experiment.py`)

| What | Value |
|---|---|
| Random flight | Ends in 35.9 steps on average; honey arrival 0% out of 200 flights; caught in the web 100% |
| Q-learning after learning (ε 0) | Averages **18.0 steps** (same as the shortest), success **100%** |
| The episode where the 20-episode success rate first passed 90% | 230 · 290 · 278 · 261 · 237 → average **259.2 episodes** |
| Average cumulative reward per ε over the last 100 episodes of learning | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Two "what-ifs" (part 6, "Exploration")

**What-if A — a world with only one honey** (table above). Starting Q at 0 with −0.01 per step makes unexplored paths (0) look better than paths already taken, so the fruit fly wanders on its own. That's why ε 0 works best, and random movement with a larger ε becomes a cost that lowers the score during learning.

**What-if B — a small honey +0.2 two steps beside the start at (1, 1, 0)** (reaching it ends the episode). The big honey's value (about 0.30) is larger than the small one's (about 0.18), but a fruit fly that tasted the small honey first stays there.

| Fruit Fly | Starting Q value | ε | Rate of going to the big honey after learning | Episode of first finding the big honey (seeds 0–4) |
|---|---|---|---|---|
| Ordinary | 0 | 0 | **0%** | Never found |
| Ordinary | 0 | 0.1 | 0% | Never found |
| Ordinary | 0 | 0.5 | 0% | Never found |
| Curious | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (average 88.4) |

Random movement (ε) alone never reached past the spider web hole; only the fruit fly that started with high hopes that "something good must be in unknown places" (optimistic initial values) found the big honey.

## Key numbers

| Key numbers | On screen | Original value from the reproduction code |
|---|---|---|
| Steps · random → after learning (shortest 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Learning episode where the success rate passed 90% | **259 episodes** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| What-if B · rate of going to big honey, ordinary → curious fruit fly | **0% → 100%** | 0.0 → 1.0 |

Others: episodes of first tasting the honey 108 · 137 · 142 · 125 · 138 → average 130 · value V after learning: start 0.302 · hole 0.596

## Parts (comic 0 + 10 more; 41 lines of dialogue + 4 comic panels)

| # | Part | Scene |
|---|---|---|
| 0 | The situation in comic form | Four comic panels (the Doctor hides the honey → the fruit fly caught in the web → a blank abacus → the coordinate grid) |
| 1 | Intro: honey instead of answers | **3D** First flight (gray, web) → flight after learning (gold, 18 steps) |
| 2 | State space and rewards | **3D** Three axes = position, six action directions, reward, 2,058 Q-table entries |
| 3 | Episodes and cumulative reward | **3D** Five random flights + discount factor γ curve |
| 4 | Value V: the color cloud | **3D** A cloud coloring the 343 positions by their values |
| 5 | Q-learning: the arrow field | **3D** Arrows of the best action across snapshots at 0–600 episodes |
| 6 | Exploration: two what-ifs | What-if A ε bars + **3D** trails of what-if B: stayed at the small honey vs curious fruit fly |
| 7 | Did it learn well? | Learning curves of step count and honey arrival rate |
| 8 | Timeline | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins & Dayan 1992 · Sutton & Barto 1998 |
| 9 | Code and results | Results table, with code highlighted per line |
| 10 | Summary and the price | First vs after learning side by side, the prices, clear event |

## Rebuilding

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

The cover, the 4 comic panels, the 3 what-if cards, and the thumbnail are 16-bit pixel art generated with Genspark (2026-11-29, prompts in `docs/genspark_prompts.md`, character reference in `docs/refs/`). `cover.py` does not overwrite existing images.

## Folder

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Sources

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Art: character pack fruitfly-lab-expressions.

---
Text · Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 助手小白的 3D 实验室 · EP.10 — 不给答案，只给一滴蜂蜜

> 监督学习（EP.07，有答案）→ 无监督学习（EP.09，无答案）→ **强化学习（用奖励代替答案）**。果蝇在 X1·X2·X3 三个轴的网格空间中飞行，即使没有人告诉答案，也只凭奖励学会去蜂蜜的路。

- 页面：`index.html`（GitHub Pages，单一文件）→ https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html
- 角色：助手小白 · 果蝇研究员（智能体，亲自飞行并试错）· 算盘宝（记录 Q 表）· 博士（漫画，藏蜂蜜的出题者）· 未公开的 X1·X2·X3（剪影）是三个轴的主人
- 问题：**即使只收到奖励而没有答案，也能学会路线吗？**

## 语言

本系列可以用韩语原版与 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址访问则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 实验世界

| 项目 | 数值 |
|---|---|
| 空间 | 7 × 7 × 7 格点 343 处。X1 = x，X2 = y（高度），X3 = z |
| 出发 · 蜂蜜 | (0, 0, 0) → (6, 6, 6)，最短 18 步 |
| 动作 | 沿 x·y·z 方向 ±1（6 种），撞墙则原地不动 |
| 奖励 | 蜂蜜 +1（结束）· 蛛网 −1（结束）· 每步 −0.01 |
| 蛛网 | 整个 x = 3 平面，只有一个孔洞 (3, 5, 1) |
| 学习 | 表格式 Q 学习，α 0.5 · γ 0.95，600 次，种子 0~4 |

## 首次运行结果（五个种子平均，`tools/experiment.py`）

| 项目 | 数值 |
|---|---|
| 随机飞行 | 平均 35.9 步结束，200 次中蜂蜜到达 0%，被蛛网粘住 100% |
| Q 学习后（ε 0） | 平均 **18.0 步**（与最短相同），成功率 **100%** |
| 最近 20 次成功率首次超过 90% 的回合 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2 次** |
| 各 ε 的最后 100 次平均累计奖励（学习中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 两个“如果”（第 6 段“探索”）

**如果 A — 只有一个蜂蜜的世界**（见上表）。Q 从 0 开始时，每步 −0.01，未去过的路（0）看起来比去过的路更好，因此果蝇会自然地四处探索。所以 ε 为 0 最好，随机移动的 ε 则成为学习中扣分的代价。

**如果 B — 在出发点两步远的 (1, 1, 0) 处放一个小蜂蜜 +0.2（到达即结束）**。大蜂蜜的价值（约 0.30）大于小蜂蜜（约 0.18），但先尝到小蜂蜜的果蝇会停在那里。

| 果蝇 | Q 初始值 | ε | 学习后前往大蜂蜜的比例 | 首次找到大蜂蜜的回合（种子 0~4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 未找到 |
| 普通 | 0 | 0.1 | 0% | 未找到 |
| 普通 | 0 | 0.5 | 0% | 未找到 |
| 好奇 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均 88.4） |

仅靠随机移动（ε）无法越过蛛网孔洞，只有“未知之处应该有好东西”而高估初始值（乐观初始化）的果蝇找到了大蜂蜜。

## 核心数字

| 核心数字 | 页面显示值 | 复现代码原始值 |
|---|---|---|
| 步数 · 随机 → 学习后（最短 18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率超过 90% 的学习回合 | **259 次** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 如果 B · 前往大蜂蜜的比例，普通 → 好奇的果蝇 | **0% → 100%** | 0.0 → 1.0 |

其他：首次尝到蜂蜜的回合 108 · 137 · 142 · 125 · 138 → 平均 130 · 学习后位置价值 V 出发 0.302 · 蛛网孔洞 0.596

## 段落（第 0 段漫画 + 10 段，台词 41 句 + 漫画 4 格）

| # | 段落 | 场景 |
|---|---|---|
| 0 | 漫画中的情况 | 漫画 4 格（博士藏蜂蜜 → 果蝇被蛛网粘住 → 空算盘 → 坐标网格） |
| 1 | 开场：不给答案，只给蜂蜜 | **3D** 最初的飞行（灰色，蛛网）→ 学习后的飞行（金色，18 步） |
| 2 | 状态空间与奖励 | **3D** 三个轴 = 位置，行动6个方向，奖励，Q表2,058个 |
| 3 | 回合与累计奖励 | **3D** 随机飞行五次 + 折扣率 γ 曲线 |
| 4 | 价值 V：彩色云 | **3D** 用位置价值为 343 处着色的云 |
| 5 | Q 学习：箭头田 | **3D** 学习 0~600 次快照中的最优动作箭头 |
| 6 | 探索：两个“如果” | 如果 A 的 ε 柱状图 + **3D** 如果 B 停留在小蜂蜜的轨迹 vs 好奇的果蝇 |
| 7 | 学得好吗？ | 步数与蜂蜜到达率学习曲线 |
| 8 | 年表 | 贝尔曼 1957 · 萨顿 1988 · 沃特金斯 1989 · 沃特金斯·达扬 1992 · 萨顿·巴托 1998 |
| 9 | 代码与结果 | 结果表，每行高亮对应代码 |
| 10 | 总结与代价 | 最初与学习后并列，代价，通关事件 |

## 重新制作

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

封面、漫画 4 格、如果卡片 3 张与缩略图为 Genspark 16 位像素画（2026-11-29，提示词 `docs/genspark_prompts.md`，角色原版 `docs/refs/`）。`cover.py` 在已有图片时不会覆盖。

## 文件夹

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出处

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 图：角色包 fruitfly-lab-expressions。

---
文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 · EP.10 — 正解の代わりにハチミツひと滴

> 教師あり学習（EP.07、正解あり）→ 教師なし学習（EP.09、正解なし）→ **強化学習（正解の代わりに報酬）**。ショウジョウバエがX1・X2・X3の3軸の格子空間を飛び、誰も正解を教えなくても、報酬だけでハチミツへの道を学びます。

- ページ：`index.html`（GitHub Pages、1ファイル） → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html
- 登場人物：助手ハル · ショウジョウバエ研究員（エージェント、自ら飛んで試行錯誤） · アバボット（Q表の記録係） · 博士（マンガ、ハチミツを隠した出題者） · 未公開の仲間X1・X2・X3（シルエット）は3軸の持ち主
- 問い：**正解がなく報酬だけを受け取っても、道を学べるだろうか？**

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 実験の世界

| 項目 | 値 |
|---|---|
| 空間 | 7 × 7 × 7の格子点343か所。X1 = x、X2 = y（高さ）、X3 = z |
| 出発 · ハチミツ | (0, 0, 0) → (6, 6, 6)、最短18歩 |
| 行動 | x・y・zの方向に±1（6種類）、壁にぶつかればその場にとどまる |
| 報酬 | ハチミツ +1（終わり）· クモの巣 −1（終わり）· 1歩 −0.01 |
| クモの巣 | x = 3の面全体、穴ひとつ (3, 5, 1) |
| 学習 | 表形式Q学習、α 0.5 · γ 0.95、600回、シード0〜4 |

## 最初の実行結果（5シードの平均、`tools/experiment.py`）

| 何 | 値 |
|---|---|
| ランダムな飛行 | 平均35.9歩で終わり、200回中ハチミツ到達0%、クモの巣に引っかかる100% |
| Q学習後（ε 0） | 平均 **18.0歩**（最短と同じ）、成功 **100%** |
| 直近20回の成功率が初めて90%を超えた回 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2回** |
| εごとの最後100回の平均累積報酬（学習中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 2つの「もし」（6番目のパート「探索」）

**「もし」A — ハチミツがひとつだけの世界**（上の表）。Qを0から開始すると、1歩ごとに−0.01のため、まだ行っていない道（0）が行った道より良く見え、ショウジョウバエは自然と動き回ります。そのため ε 0が最も良く、でたらめに動くεは学習中に点数を下げる代償になります。

**「もし」B — 出発から2歩の横 (1, 1, 0) に小さなハチミツ +0.2（着いたら終わり）**。大きなハチミツの値（約0.30）は小さなハチミツ（約0.18）より大きいのですが、小さなハチミツを先に味わったショウジョウバエはそこに留まってしまいます。

| ショウジョウバエ | Qの初期値 | ε | 学習後に大きなハチミツへ行く割合 | 大きなハチミツを初めて見つけた回（シード0〜4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 見つからず |
| 普通 | 0 | 0.1 | 0% | 見つからず |
| 普通 | 0 | 0.5 | 0% | 見つからず |
| 好奇心 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均88.4） |

でたらめな動き（ε）だけでは、クモの巣の穴の向こうまで届きませんでした。「分からない場所には良いものがあるはず」と期待を高く始めたショウジョウバエ（楽観的初期値）だけが、大きなハチミツを見つけました。

## 要の数字

| 要の数字 | 画面の値 | 再現コードの元の値 |
|---|---|---|
| 歩数 · ランダム → 学習後（最短18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率90%を超えた学習の回 | **259回** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 「もし」B · 大きなハチミツへ行く割合、普通 → 好奇心のあるショウジョウバエ | **0% → 100%** | 0.0 → 1.0 |

その他：ハチミツを初めて味わった回 108 · 137 · 142 · 125 · 138 → 平均130 · 学習後の場所の価値V 出発 0.302 · クモの巣の穴 0.596

## パート（0番のマンガ + 10個、セリフ41個 + マンガ4）

| # | パート | 場面 |
|---|---|---|
| 0 | マンガで見る状況 | マンガ4コマ（博士がハチミツを隠す → クモの巣に引っかかるショウジョウバエ → 空のそろばん → 座標格子） |
| 1 | 導入：正解の代わりにハチミツ | **3D** 最初の飛行（灰色、クモの巣）→ 学習後の飛行（金色、18歩） |
| 2 | 状態空間と報酬 | **3D** 3軸 = 位置、行動6方向、報酬、Q表2,058個 |
| 3 | エピソードと累積報酬 | **3D** ランダムな飛行5回 + 割引率γの曲線 |
| 4 | 価値V：色の雲 | **3D** 343か所を価値で塗った雲 |
| 5 | Q学習：矢印の畑 | **3D** 学習0〜600回のスナップショットの最善行動の矢印 |
| 6 | 探索：2つの「もし」 | 「もし」Aのεの棒 + **3D** 「もし」B 小さなハチミツにとどまった軌跡 vs 好奇心のあるショウジョウバエ |
| 7 | ちゃんと学べたかな？ | 歩数・ハチミツ到達割合の学習曲線 |
| 8 | 年表 | ベルマン1957 · サットン1988 · ワトキンス1989 · ワトキンス・ダヤン1992 · サットン・バルトー1998 |
| 9 | コードと結果 | 結果表、行ごとにコードを強調 |
| 10 | まとめと代償 | 最初 と 学習後 を並べる、代償、クリアのイベント |

## 作り直す

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

表紙・マンガ4コマ・「もし」カード3枚・サムネイルはGenspark 16ビットのピクセルアートです（2026-11-29、指示文 `docs/genspark_prompts.md`、キャラクターの正本 `docs/refs/`）。`cover.py` は絵があれば上書きしません。

## フォルダ

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出典

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 絵：キャラクターパック fruitfly-lab-expressions.

---
文 · 安相善（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi · EP.10 — shakar oʻrniga asal tomchisi

> Nazoratli oʻrganish (EP.07, javob bor) → nazoratsiz oʻrganish (EP.09, javob yoʻq) → **mustahkamlovchi oʻrganish (javob oʻrniga mukofot)**. Ari X1·X2·X3 uch oʻqli panjara fazosida uchadi va hech kim javobni aytmasa ham faqat mukofotlar bilan asal yoʻlini oʻrganadi.

- Sahifa: `index.html` (GitHub Pages, bitta fayl) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html
- Ishtirokchilar: yordamchi Haru · ari tadqiqotchisi (agent, oʻzi uchib xato-tuzatish orqali oʻrganadi) · AbaBot (Q-jadval yozuvchisi) · doktor (komiks, asalni yashirgan tuzuvchi) · hali ochilmagan X1·X2·X3 (siluet) — uch oʻqning egalari
- Savol: **Javobsiz, faqat mukofot bilan ham yoʻlni oʻrganish mumkinmi?**

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki oʻng pastki 🌐 bannerdan tanlanadi. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tajriba dunyosi

| Element | Qiymat |
|---|---|
| Fazo | 7 × 7 × 7 panjara nuqtasi, 343 joy. X1 = x, X2 = y (balandlik), X3 = z |
| Boshlanish · asal | (0, 0, 0) → (6, 6, 6), eng qisqa 18 qadam |
| Harakat | x·y·z boʻylab ±1 (6 xil), devorga urilsa joyida qoladi |
| Mukofot | Asal +1 (tugash) · oʻrgimchak toʻri −1 (tugash) · bir qadam −0.01 |
| Oʻrgimchak toʻri | Butun x = 3 tekisligi, bitta teshik (3, 5, 1) |
| Oʻrganish | Jadval usulidagi Q-oʻrganish, α 0.5 · γ 0.95, 600 marta, urugʻ 0–4 |

## Birinchi ishga tushirish natijasi (besh urugʻ oʻrtachasi, `tools/experiment.py`)

| Nima | Qiymat |
|---|---|
| Tasodifiy uchish | Oʻrtacha 35.9 qadamda tugaydi, 200 tadan asal 0%, oʻrgimchak toʻriga ilinish 100% |
| Q-oʻrganishdan keyin (ε 0) | Oʻrtacha **18.0 qadam** (eng qisqa bilan teng), muvaffaqiyat **100%** |
| Oxirgi 20 uchishdagi muvaffaqiyat birinchi marta 90% dan oshgan uchish | 230 · 290 · 278 · 261 · 237 → oʻrtacha **259.2 marta** |
| ε boʻyicha oxirgi 100 ta oʻrtacha yigʻilgan mukofot (oʻrganish davomida) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Ikki «agar» (6-qism «tadqiqot»)

**Agar A — faqat bitta asal boʻlgan dunyo** (yuqoridagi jadval). Q ni 0 dan boshlasak, har qadamda −0.01 boʻlgani uchun hali bormagan yoʻl (0) bordan yaxshi koʻrinib, ari oʻzi aylanadi. Shuning uchun ε 0 eng yaxshi, tasodifiy harakat qilgan ε esa oʻrganish davomida ballni kamaytiradi.

**Agar B — boshlanishdan ikki qadam narida (1, 1, 0) kichik asal +0.2 (yetganda tugaydi)**. Katta asalning qiymati (taxminan 0.30) kichik asalnikidan (taxminan 0.18) katta, ammo kichik asalni birinchi tatigan ari oʻsha yerda qolib ketadi.

| Pashsha | Q boshlangʻich qiymati | ε | Oʻrganishdan keyin katta asalga borish ulushi | Katta asalni birinchi topgan uchish (urugʻ 0–4) |
|---|---|---|---|---|
| Oddiy | 0 | 0 | **0%** | Topilmadi |
| Oddiy | 0 | 0.1 | 0% | Topilmadi |
| Oddiy | 0 | 0.5 | 0% | Topilmadi |
| Qiziquvchan | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (oʻrtacha 88.4) |

Faqat tasodifiy harakat (ε) bilan oʻrgimchak toʻri teshigidan narigi tomonga yetib boʻlmadi. «Noma'lum joyda yaxshi narsa bor» deb boshlangʻich qiymatni yuqori qoʻygan ari (optimistik boshlangʻich qiymat) faqat katta asalni topdi.

## Asosiy raqamlar

| Asosiy raqamlar | Ekrandagi qiymat | Takrorlash kodidagi asl qiymat |
|---|---|---|
| Qadamlar soni · tasodifiy → oʻrganishdan keyin (eng qisqa 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| 90% dan oshgan oʻrganish uchishi | **259 marta** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Agar B · katta asalga borish ulushi, oddiy → qiziquvchan ari | **0% → 100%** | 0.0 → 1.0 |

Boshqa: asalni birinchi tatgan uchish 108 · 137 · 142 · 125 · 138 → oʻrtacha 130 · oʻrganishdan keyingi joy qiymati V: boshlanish 0.302 · oʻrgimchak toʻri teshigi 0.596

## Qismlar (0-komiks + 10 ta, replika 41 ta + komiks 4)

| # | Qism | Sahna |
|---|---|---|
| 0 | Komikslarda vaziyat | 4 komiks kadr (doktor asalni yashiradi → oʻrgimchak toʻriga ilingan ari → boʻsh hisobchot → koordinata panjarasi) |
| 1 | Kirish: javobsiz, asal bilan | **3D** Birinchi uchish (kulrang, oʻrgimchak toʻri) → oʻrganishdan keyingi uchish (oltin, 18 qadam) |
| 2 | Holat fazosi va mukofot | **3D** Uchta oʻq = joy, 6 ta harakat yoʻnalishi, mukofot, 2 058 ta Q-jadval raqami |
| 3 | Epizod va yigʻilgan mukofot | **3D** Beshta tasodifiy uchish + chegirma koeffitsienti γ egri chizigʻi |
| 4 | Qiymat V: rangli bulut | **3D** 343 joyni qiymat boʻyicha boʻyagan bulut |
| 5 | Q-oʻrganish: oʻqli dala | **3D** 0–600 marta oʻrganish suratlaridagi eng yaxshi harakat oʻqlari |
| 6 | Tadqiqot: ikki «agar» | Agar A ε ustunlari + **3D** agar B kichik asalda qolgan iz va qiziquvchan ari |
| 7 | Yaxshi oʻrgandimmi? | Qadamlar va asalga yetish ulushi egri chizigʻi |
| 8 | Xronologiya | Bellman 1957 · Sutton 1988 · Vatkins 1989 · Vatkins–Dayan 1992 · Sutton–Barto 1998 |
| 9 | Kod va natija | Natijalar jadvali, har qator kodi ajratib koʻrsatilgan |
| 10 | Xulosa va narx | Birinchi va oʻrganishdan keyingi uchish yonma-yon, narx, yakuniy hodisa |

## Qayta yaratish

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Muqova, 4 komiks kadr, 3 «agar» kartasi va miniatyura — Genspark 16-bit piksel rasmi (2026-11-29, buyruq `docs/genspark_prompts.md`, belgi asl nusxalari `docs/refs/`). `cover.py` rasm bor boʻlsa uni qayta yozmaydi.

## Papka

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Manba

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Rasmlar: belgilar toʻplami fruitfly-lab-expressions.

---
Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория ассистента Ха-ру · EP.10 — не эталон, а капля мёда

> Обучение с учителем (EP.07, есть ответы) → обучение без учителя (EP.09, ответов нет) → **обучение с подкреплением (вместо ответа — награда)**. Дрозофила летает по решётке трёх осей X1·X2·X3, и даже без подсказок ответов учится находить мёд только по наградам.

- Страница: `index.html` (GitHub Pages, один файл) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html
- Действующие лица: ассистент Ха-ру · дрозофила-исследователь (агент, учится методом проб и ошибок) · АбаБот (ведёт таблицу Q) · Доктор (комикс, спрятал мёд) · X1–X3 (ещё не открытые члены команды, хозяева трёх осей)
- Вопрос: **можно ли научиться находить путь, получая только награды, без правильных ответов?**

## Язык

Эта серия доступна на корейском оригинале и на шести других языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Если вы зашли по адресу перевода, страница открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` (или другой код).
- Файлы версий языков имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Экспериментальный мир

| Пункт | Значение |
|---|---|
| Пространство | Сетка 7 × 7 × 7 точек: 343 клетки. X1 = x, X2 = y (высота), X3 = z |
| Старт · мёд | (0, 0, 0) → (6, 6, 6), минимум 18 шагов |
| Действия | ±1 по осям x, y, z (6 вариантов), в стену — остаётся на месте |
| Награды | мёд +1 (конец) · паутина −1 (конец) · шаг −0.01 |
| Паутина | вся плоскость x = 3, одна дыра (3, 5, 1) |
| Обучение | Табличное Q-обучение, α 0.5 · γ 0.95, 600 эпизодов, сиды 0–4 |

## Первые результаты (среднее по 5 сидам, `tools/experiment.py`)

| Что | Значение |
|---|---|
| Полёт наугад | в среднем 35.9 шага до конца, из 200 полётов мёд 0%, паутина 100% |
| После обучения Q-обучения (ε 0) | в среднем **18.0 шагов** (как минимум), успех **100%** |
| Полёт, на котором успех за последние 20 полётов впервые превысил 90% | 230 · 290 · 278 · 261 · 237 → в среднем **259.2 полёта** |
| Средняя суммарная награда по ε за последние 100 полётов (при обучении) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Два «а что если» (часть 6 «Исследование»)

**Что если A — мир с одним мёдом** (таблица выше). Если Q стартует с 0, при шаге −0.01 непроверенный путь (0) кажется лучше пройденного, и дрозофила сама бродит. Поэтому ε 0 лучше всего, а случайные движения при ε — это потеря очков во время обучения.

**Что если B — маленький мёд +0.2 в двух шагах от старта (1, 1, 0), после него эпизод заканчивается**. Ценность большого мёда (около 0.30) выше маленького (около 0.18), но дрозофила, попробовавшая маленький мёд первой, остаётся рядом с ним.

| Дрозофила | Стартовое значение Q | ε | Доля движения к большому мёду после обучения | Полёт, на котором впервые найден большой мёд (сиды 0–4) |
|---|---|---|---|---|
| обычная | 0 | 0 | **0%** | не найден |
| обычная | 0 | 0.1 | 0% | не найден |
| обычная | 0 | 0.5 | 0% | не найден |
| любопытная | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (в среднем 88.4) |

Одних случайных движений (ε) не хватило, чтобы перелететь через дыру в паутине. Только дрозофила, которая начала с высоких ожиданий «в неизвестном есть что-то хорошее» (оптимистичная инициализация), нашла большой мёд.

## Ключевые числа

| Ключевые числа | Значение на экране | Исходное значение кода |
|---|---|---|
| Число шагов · наугад → после обучения (минимум 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Полёт обучения, на котором успех впервые превысил 90% | **259** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Что если B · доля движения к большому мёду, обычная → любопытная дрозофила | **0% → 100%** | 0.0 → 1.0 |

Прочее: полёты, на которых впервые найден мёд — 108 · 137 · 142 · 125 · 138 → в среднем 130 · ценность клетки V после обучения: старт 0.302 · клетка у дыры 0.596

## Части (часть 0 — комикс + 10 частей, 41 реплика + 4 кадра комикса)

| # | Часть | Сцена |
|---|---|---|
| 0 | Ситуация в комиксе | Комикс из 4 кадров (Доктор прячет мёд → дрозофила застряла в паутине → пустые счёты → координатная сетка) |
| 1 | Вступление: не эталон, а мёд | **3D** первый полёт (серый, паутина) → полёт после обучения (золотой, 18 шагов) |
| 2 | Пространство состояний и награды | **3D**: три оси = положение, шесть действий, награда, таблица Q из 2 058 чисел |
| 3 | Эпизоды и суммарная награда | **3D** пять полётов наугад + кривая коэффициента дисконтирования γ |
| 4 | Ценность V: облако цветов | **3D** 343 клетки, окрашенные ценностью |
| 5 | Q-обучение: поле стрелок | **3D** стрелки лучших действий на снимках обучения 0–600 полётов |
| 6 | Исследование: два «а что если» | Полоски ε для «что если A» + **3D** «что если B»: след застрявшей на маленьком мёде обычной дрозофилы и любопытной |
| 7 | Ты хорошо выучила? | Кривые обучения: число шагов и доля прилётов к мёду |
| 8 | Хронология | Беллман 1957 · Саттон 1988 · Уоткинс 1989 · Уоткинс и Даян 1992 · Саттон и Барто 1998 |
| 9 | Код и результаты | Таблица результатов, код подсвечен по строкам |
| 10 | Итоги и цена | Рядом первый полёт и полёт после обучения, цена, финишное событие |

## Как воссоздать

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Обложка, комикс из 4 кадров, 3 карточки «что если» и миниатюра — иллюстрации в 16-битном пиксель-арте от Genspark (2026-11-29, инструкции `docs/genspark_prompts.md`, эталон персонажей `docs/refs/`). `cover.py` не перезаписывает существующие изображения.

## Папка

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Источник

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Рисунки: набор персонажей fruitfly-lab-expressions.

---
Текст · Ан Сансун (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru · EP.10 — Không đáp án, chỉ một giọt mật ong

> Học có giám sát (EP.07, có đáp án) → Học không giám sát (EP.09, không đáp án) → **Học tăng cường (phần thưởng thay cho đáp án)**. Ruồi giấm bay trong không gian lưới ba trục X1·X2·X3, và dù không ai chỉ đáp án, nó vẫn học đường đến mật ong chỉ bằng phần thưởng.

- Trang: `index.html` (GitHub Pages, một tệp) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html
- Nhân vật: trợ lý Haru · ruồi giấm nghiên cứu viên (tác nhân, tự bay và thử sai) · AbaBot (ghi bảng Q) · Tiến sĩ (truyện tranh, người ra đề giấu mật ong) · các thành viên chưa công bố X1·X2·X3 (bóng) là chủ của ba trục
- Câu hỏi: **Chỉ nhận phần thưởng mà không có đáp án, có học được đường đi không?**

## Ngôn ngữ

Bộ này có bản gốc tiếng Hàn và sáu bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở ô 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Thế giới thí nghiệm

| Mục | Giá trị |
|---|---|
| Không gian | Lưới 7 × 7 × 7 gồm 343 điểm. X1 = x, X2 = y (độ cao), X3 = z |
| Xuất phát · mật ong | (0, 0, 0) → (6, 6, 6), ngắn nhất 18 bước |
| Hành động | ±1 theo hướng x·y·z (6 loại), đụng tường thì đứng yên |
| Phần thưởng | Mật ong +1 (kết thúc) · mạng nhện −1 (kết thúc) · mỗi bước −0.01 |
| Mạng nhện | Toàn bộ mặt phẳng x = 3, một lỗ duy nhất (3, 5, 1) |
| Học | Q-learning bảng, α 0.5 · γ 0.95, 600 lượt, seed 0~4 |

## Kết quả chạy đầu tiên (trung bình 5 seed, `tools/experiment.py`)

| Gì | Giá trị |
|---|---|
| Bay ngẫu nhiên | Trung bình 35.9 bước thì kết thúc, trong 200 lần mật ong đến 0%, vướng mạng nhện 100% |
| Sau học Q-learning (ε 0) | Trung bình **18.0 bước** (bằng mức ngắn nhất), thành công **100%** |
| Lần mà tỉ lệ thành công 20 lần gần nhất lần đầu vượt 90% | 230 · 290 · 278 · 261 · 237 → trung bình **259.2 lần** |
| Phần thưởng tích lũy trung bình 100 lần cuối theo ε (khi học) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Hai 'giả thiết' (phần 6 'Thăm dò')

**Giả thiết A — thế giới chỉ có một mật ong** (bảng trên). Khi bắt đầu Q từ 0, mỗi bước −0.01 nên đường chưa đi (0) trông tốt hơn đường đã đi, ruồi tự đi thăm dò. Vì vậy ε 0 tốt nhất, còn đi ngẫu nhiên theo ε là cái giá làm giảm điểm khi học.

**Giả thiết B — mật nhỏ +0.2 đặt cách xuất phát hai bước ở (1, 1, 0) (đến là kết thúc)**. Giá trị mật lớn (khoảng 0.30) lớn hơn mật nhỏ (khoảng 0.18), nhưng ruồi đã nếm mật nhỏ trước sẽ đứng lại đó.

| Ruồi giấm | Giá trị bắt đầu của Q | ε | Tỉ lệ đi đến mật lớn sau khi học | Lần đầu tìm thấy mật lớn (seed 0~4) |
|---|---|---|---|---|
| Thường | 0 | 0 | **0%** | Không tìm thấy |
| Thường | 0 | 0.1 | 0% | Không tìm thấy |
| Thường | 0 | 0.5 | 0% | Không tìm thấy |
| Tò mò | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (trung bình 88.4) |

Chỉ bằng di chuyển ngẫu nhiên (ε) thì không vượt được qua lỗ mạng nhện, chỉ có ruồi bắt đầu với kỳ vọng cao (khởi tạo lạc quan) "chỗ chưa biết chắc có thứ tốt" mới tìm được mật lớn.

## Con số cốt lõi

| Con số cốt lõi | Giá trị trên màn hình | Giá trị gốc của mã tái lập |
|---|---|---|
| Số bước · ngẫu nhiên → sau học (ngắn nhất 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Lần học mà tỉ lệ thành công vượt 90% | **259 lần** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Giả thiết B · tỉ lệ đi đến mật lớn, ruồi thường → ruồi tò mò | **0% → 100%** | 0.0 → 1.0 |

Khác: lần đầu nếm mật 108 · 137 · 142 · 125 · 138 → trung bình 130 · giá trị ô sau học V xuất phát 0.302 · lỗ mạng nhện 0.596

## Phần (truyện 0 + 10 phần, 41 câu thoại + truyện 4)

| # | Phần | Cảnh |
|---|---|---|
| 0 | Tình huống bằng truyện tranh | Truyện 4 khung (Tiến sĩ giấu mật → ruồi vướng mạng nhện → bảng tính trống → lưới tọa độ) |
| 1 | Mở đầu: không đáp án, chỉ mật ong | **3D** Lần bay đầu (xám, mạng nhện) → lần bay sau khi học (vàng, 18 bước) |
| 2 | Không gian trạng thái và phần thưởng | **3D** ba trục = vị trí, 6 hướng hành động, phần thưởng, bảng Q 2.058 ô |
| 3 | Tập và phần thưởng tích lũy | **3D** Năm lần bay ngẫu nhiên + đường cong chiết khấu γ |
| 4 | Giá trị V: đám mây màu | **3D** Đám mây tô 343 ô theo giá trị ô |
| 5 | Q-learning: bãi mũi tên | **3D** Mũi tên hành động tốt nhất ở ảnh chụp lần 0~600 |
| 6 | Thăm dò: hai giả thiết | Thanh ε giả thiết A + **3D** vệt ở mật nhỏ giả thiết B: ruồi thường so với ruồi tò mò |
| 7 | Đã học tốt chưa? | Đường cong học: số bước và tỉ lệ đến mật ong |
| 8 | Dòng thời gian | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins·Dayan 1992 · Sutton·Barto 1998 |
| 9 | Mã và kết quả | Bảng kết quả, làm sáng mã tương ứng từng dòng |
| 10 | Tổng kết và cái giá | Đặt cạnh nhau lần đầu và sau học, cái giá, sự kiện hoàn thành |

## Làm lại

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Bìa, truyện 4 khung, 3 thẻ giả thiết và ảnh thu nhỏ là tranh pixel 16-bit từ Genspark (2026-11-29, chỉ dẫn `docs/genspark_prompts.md`, bản chuẩn nhân vật `docs/refs/`). `cover.py` không ghi đè khi đã có tranh.

## Thư mục

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Nguồn

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Hình: bộ nhân vật fruitfly-lab-expressions.

---
Văn · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Phòng thí nghiệm 3D của trợ lý Haru · EP.10 — Không đáp án, chỉ một giọt mật ong

> Học có giám sát (EP.07, có đáp án) → Học không giám sát (EP.09, không đáp án) → **Học tăng cường (phần thưởng thay cho đáp án)**. Ruồi giấm bay trong không gian lưới ba trục X1·X2·X3, và dù không ai chỉ đáp án, nó vẫn học đường đến mật ong chỉ bằng phần thưởng.

- Trang: `index.html` (GitHub Pages, một tệp) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html
- Nhân vật: trợ lý Haru · ruồi giấm nghiên cứu viên (tác nhân, tự bay và thử sai) · AbaBot (ghi bảng Q) · Tiến sĩ (truyện tranh, người ra đề giấu mật ong) · các thành viên chưa công bố X1·X2·X3 (bóng) là chủ của ba trục
- Câu hỏi: **Chỉ nhận phần thưởng mà không có đáp án, có học được đường đi không?**

## Ngôn ngữ

Bộ này có bản gốc tiếng Hàn và sáu bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở ô 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Thế giới thí nghiệm

| Mục | Giá trị |
|---|---|
| Không gian | Lưới 7 × 7 × 7 gồm 343 điểm. X1 = x, X2 = y (độ cao), X3 = z |
| Xuất phát · mật ong | (0, 0, 0) → (6, 6, 6), ngắn nhất 18 bước |
| Hành động | ±1 theo hướng x·y·z (6 loại), đụng tường thì đứng yên |
| Phần thưởng | Mật ong +1 (kết thúc) · mạng nhện −1 (kết thúc) · mỗi bước −0.01 |
| Mạng nhện | Toàn bộ mặt phẳng x = 3, một lỗ duy nhất (3, 5, 1) |
| Học | Q-learning bảng, α 0.5 · γ 0.95, 600 lượt, seed 0~4 |

## Kết quả chạy đầu tiên (trung bình 5 seed, `tools/experiment.py`)

| Gì | Giá trị |
|---|---|
| Bay ngẫu nhiên | Trung bình 35.9 bước thì kết thúc, trong 200 lần mật ong đến 0%, vướng mạng nhện 100% |
| Sau học Q-learning (ε 0) | Trung bình **18.0 bước** (bằng mức ngắn nhất), thành công **100%** |
| Lần mà tỉ lệ thành công 20 lần gần nhất lần đầu vượt 90% | 230 · 290 · 278 · 261 · 237 → trung bình **259.2 lần** |
| Phần thưởng tích lũy trung bình 100 lần cuối theo ε (khi học) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Hai 'giả thiết' (phần 6 'Thăm dò')

**Giả thiết A — thế giới chỉ có một mật ong** (bảng trên). Khi bắt đầu Q từ 0, mỗi bước −0.01 nên đường chưa đi (0) trông tốt hơn đường đã đi, ruồi tự đi thăm dò. Vì vậy ε 0 tốt nhất, còn đi ngẫu nhiên theo ε là cái giá làm giảm điểm khi học.

**Giả thiết B — mật nhỏ +0.2 đặt cách xuất phát hai bước ở (1, 1, 0) (đến là kết thúc)**. Giá trị mật lớn (khoảng 0.30) lớn hơn mật nhỏ (khoảng 0.18), nhưng ruồi đã nếm mật nhỏ trước sẽ đứng lại đó.

| Ruồi giấm | Giá trị bắt đầu của Q | ε | Tỉ lệ đi đến mật lớn sau khi học | Lần đầu tìm thấy mật lớn (seed 0~4) |
|---|---|---|---|---|
| Thường | 0 | 0 | **0%** | Không tìm thấy |
| Thường | 0 | 0.1 | 0% | Không tìm thấy |
| Thường | 0 | 0.5 | 0% | Không tìm thấy |
| Tò mò | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (trung bình 88.4) |

Chỉ bằng di chuyển ngẫu nhiên (ε) thì không vượt được qua lỗ mạng nhện, chỉ có ruồi bắt đầu với kỳ vọng cao (khởi tạo lạc quan) "chỗ chưa biết chắc có thứ tốt" mới tìm được mật lớn.

## Con số cốt lõi

| Con số cốt lõi | Giá trị trên màn hình | Giá trị gốc của mã tái lập |
|---|---|---|
| Số bước · ngẫu nhiên → sau học (ngắn nhất 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Lần học mà tỉ lệ thành công vượt 90% | **259 lần** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Giả thiết B · tỉ lệ đi đến mật lớn, ruồi thường → ruồi tò mò | **0% → 100%** | 0.0 → 1.0 |

Khác: lần đầu nếm mật 108 · 137 · 142 · 125 · 138 → trung bình 130 · giá trị ô sau học V xuất phát 0.302 · lỗ mạng nhện 0.596

## Phần (truyện 0 + 10 phần, 41 câu thoại + truyện 4)

| # | Phần | Cảnh |
|---|---|---|
| 0 | Tình huống bằng truyện tranh | Truyện 4 khung (Tiến sĩ giấu mật → ruồi vướng mạng nhện → bảng tính trống → lưới tọa độ) |
| 1 | Mở đầu: không đáp án, chỉ mật ong | **3D** Lần bay đầu (xám, mạng nhện) → lần bay sau khi học (vàng, 18 bước) |
| 2 | Không gian trạng thái và phần thưởng | **3D** ba trục = vị trí, 6 hướng hành động, phần thưởng, bảng Q 2.058 ô |
| 3 | Tập và phần thưởng tích lũy | **3D** Năm lần bay ngẫu nhiên + đường cong chiết khấu γ |
| 4 | Giá trị V: đám mây màu | **3D** Đám mây tô 343 ô theo giá trị ô |
| 5 | Q-learning: bãi mũi tên | **3D** Mũi tên hành động tốt nhất ở ảnh chụp lần 0~600 |
| 6 | Thăm dò: hai giả thiết | Thanh ε giả thiết A + **3D** vệt ở mật nhỏ giả thiết B: ruồi thường so với ruồi tò mò |
| 7 | Đã học tốt chưa? | Đường cong học: số bước và tỉ lệ đến mật ong |
| 8 | Dòng thời gian | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins·Dayan 1992 · Sutton·Barto 1998 |
| 9 | Mã và kết quả | Bảng kết quả, làm sáng mã tương ứng từng dòng |
| 10 | Tổng kết và cái giá | Đặt cạnh nhau lần đầu và sau học, cái giá, sự kiện hoàn thành |

## Làm lại

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Bìa, truyện 4 khung, 3 thẻ giả thiết và ảnh thu nhỏ là tranh pixel 16-bit từ Genspark (2026-11-29, chỉ dẫn `docs/genspark_prompts.md`, bản chuẩn nhân vật `docs/refs/`). `cover.py` không ghi đè khi đã có tranh.

## Thư mục

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Nguồn

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Hình: bộ nhân vật fruitfly-lab-expressions.

---
Văn · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="en"></a>

# Assistant Haru's 3D Lab · EP.10 — A drop of honey instead of answers

> Supervised learning (EP.07, with answers) → unsupervised learning (EP.09, no answers) → **reinforcement learning (rewards instead of answers)**. A fruit fly flies through a grid space with three axes X1, X2, and X3, and learns the route to honey from rewards alone, even though no one tells it the answer.

- Page: `index.html` (GitHub Pages, one file) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html
- Cast: Assistant Haru · the Fruit Fly Researcher (agent, learns by trial and error from flying itself) · AbaBot (keeps the Q-table records) · the Doctor (comic, the quizmaster who hid the honey) · the unreleased family X1·X2·X3 (silhouettes), the owners of the three axes
- Question: **Can it learn the path from rewards alone, with no answers?**

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: when you first visit the Korean page and your browser language is supported, it moves you to that language edition. If you open a translated URL, it opens as is.
- Add `?lang=en` or similar to the end of the address to open that language directly.
- Language edition files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Experiment world

| Item | Value |
|---|---|
| Space | 343 grid points in a 7 × 7 × 7 grid. X1 = x, X2 = y (height), X3 = z |
| Start · honey | (0, 0, 0) → (6, 6, 6), shortest 18 steps |
| Actions | ±1 along x, y, z (6 actions); bumping into a wall keeps it in place |
| Rewards | Honey +1 (end) · spider web −1 (end) · each step −0.01 |
| Spider web | The whole plane x = 3, with a single hole (3, 5, 1) |
| Learning | Tabular Q-learning, α 0.5 · γ 0.95, 600 episodes, seeds 0–4 |

## First run results (average of 5 seeds, `tools/experiment.py`)

| What | Value |
|---|---|
| Random flight | Ends in 35.9 steps on average; honey arrival 0% out of 200 flights; caught in the web 100% |
| Q-learning after learning (ε 0) | Averages **18.0 steps** (same as the shortest), success **100%** |
| The episode where the 20-episode success rate first passed 90% | 230 · 290 · 278 · 261 · 237 → average **259.2 episodes** |
| Average cumulative reward per ε over the last 100 episodes of learning | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Two "what-ifs" (part 6, "Exploration")

**What-if A — a world with only one honey** (table above). Starting Q at 0 with −0.01 per step makes unexplored paths (0) look better than paths already taken, so the fruit fly wanders on its own. That's why ε 0 works best, and random movement with a larger ε becomes a cost that lowers the score during learning.

**What-if B — a small honey +0.2 two steps beside the start at (1, 1, 0)** (reaching it ends the episode). The big honey's value (about 0.30) is larger than the small one's (about 0.18), but a fruit fly that tasted the small honey first stays there.

| Fruit Fly | Starting Q value | ε | Rate of going to the big honey after learning | Episode of first finding the big honey (seeds 0–4) |
|---|---|---|---|---|
| Ordinary | 0 | 0 | **0%** | Never found |
| Ordinary | 0 | 0.1 | 0% | Never found |
| Ordinary | 0 | 0.5 | 0% | Never found |
| Curious | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (average 88.4) |

Random movement (ε) alone never reached past the spider web hole; only the fruit fly that started with high hopes that "something good must be in unknown places" (optimistic initial values) found the big honey.

## Key numbers

| Key numbers | On screen | Original value from the reproduction code |
|---|---|---|
| Steps · random → after learning (shortest 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Learning episode where the success rate passed 90% | **259 episodes** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| What-if B · rate of going to big honey, ordinary → curious fruit fly | **0% → 100%** | 0.0 → 1.0 |

Others: episodes of first tasting the honey 108 · 137 · 142 · 125 · 138 → average 130 · value V after learning: start 0.302 · hole 0.596

## Parts (comic 0 + 10 more; 41 lines of dialogue + 4 comic panels)

| # | Part | Scene |
|---|---|---|
| 0 | The situation in comic form | Four comic panels (the Doctor hides the honey → the fruit fly caught in the web → a blank abacus → the coordinate grid) |
| 1 | Intro: honey instead of answers | **3D** First flight (gray, web) → flight after learning (gold, 18 steps) |
| 2 | State space and rewards | **3D** Three axes = position, six action directions, reward, 2,058 Q-table entries |
| 3 | Episodes and cumulative reward | **3D** Five random flights + discount factor γ curve |
| 4 | Value V: the color cloud | **3D** A cloud coloring the 343 positions by their values |
| 5 | Q-learning: the arrow field | **3D** Arrows of the best action across snapshots at 0–600 episodes |
| 6 | Exploration: two what-ifs | What-if A ε bars + **3D** trails of what-if B: stayed at the small honey vs curious fruit fly |
| 7 | Did it learn well? | Learning curves of step count and honey arrival rate |
| 8 | Timeline | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins & Dayan 1992 · Sutton & Barto 1998 |
| 9 | Code and results | Results table, with code highlighted per line |
| 10 | Summary and the price | First vs after learning side by side, the prices, clear event |

## Rebuilding

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

The cover, the 4 comic panels, the 3 what-if cards, and the thumbnail are 16-bit pixel art generated with Genspark (2026-11-29, prompts in `docs/genspark_prompts.md`, character reference in `docs/refs/`). `cover.py` does not overwrite existing images.

## Folder

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Sources

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Art: character pack fruitfly-lab-expressions.

---
Text · Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 助手小白的 3D 实验室 · EP.10 — 不给答案，只给一滴蜂蜜

> 监督学习（EP.07，有答案）→ 无监督学习（EP.09，无答案）→ **强化学习（用奖励代替答案）**。果蝇在 X1·X2·X3 三个轴的网格空间中飞行，即使没有人告诉答案，也只凭奖励学会去蜂蜜的路。

- 页面：`index.html`（GitHub Pages，单一文件）→ https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html
- 角色：助手小白 · 果蝇研究员（智能体，亲自飞行并试错）· 算盘宝（记录 Q 表）· 博士（漫画，藏蜂蜜的出题者）· 未公开的 X1·X2·X3（剪影）是三个轴的主人
- 问题：**即使只收到奖励而没有答案，也能学会路线吗？**

## 语言

本系列可以用韩语原版与 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言是受支持的语言，会切换到该语言版本。通过译文地址访问则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 实验世界

| 项目 | 数值 |
|---|---|
| 空间 | 7 × 7 × 7 格点 343 处。X1 = x，X2 = y（高度），X3 = z |
| 出发 · 蜂蜜 | (0, 0, 0) → (6, 6, 6)，最短 18 步 |
| 动作 | 沿 x·y·z 方向 ±1（6 种），撞墙则原地不动 |
| 奖励 | 蜂蜜 +1（结束）· 蛛网 −1（结束）· 每步 −0.01 |
| 蛛网 | 整个 x = 3 平面，只有一个孔洞 (3, 5, 1) |
| 学习 | 表格式 Q 学习，α 0.5 · γ 0.95，600 次，种子 0~4 |

## 首次运行结果（五个种子平均，`tools/experiment.py`）

| 项目 | 数值 |
|---|---|
| 随机飞行 | 平均 35.9 步结束，200 次中蜂蜜到达 0%，被蛛网粘住 100% |
| Q 学习后（ε 0） | 平均 **18.0 步**（与最短相同），成功率 **100%** |
| 最近 20 次成功率首次超过 90% 的回合 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2 次** |
| 各 ε 的最后 100 次平均累计奖励（学习中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 两个“如果”（第 6 段“探索”）

**如果 A — 只有一个蜂蜜的世界**（见上表）。Q 从 0 开始时，每步 −0.01，未去过的路（0）看起来比去过的路更好，因此果蝇会自然地四处探索。所以 ε 为 0 最好，随机移动的 ε 则成为学习中扣分的代价。

**如果 B — 在出发点两步远的 (1, 1, 0) 处放一个小蜂蜜 +0.2（到达即结束）**。大蜂蜜的价值（约 0.30）大于小蜂蜜（约 0.18），但先尝到小蜂蜜的果蝇会停在那里。

| 果蝇 | Q 初始值 | ε | 学习后前往大蜂蜜的比例 | 首次找到大蜂蜜的回合（种子 0~4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 未找到 |
| 普通 | 0 | 0.1 | 0% | 未找到 |
| 普通 | 0 | 0.5 | 0% | 未找到 |
| 好奇 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均 88.4） |

仅靠随机移动（ε）无法越过蛛网孔洞，只有“未知之处应该有好东西”而高估初始值（乐观初始化）的果蝇找到了大蜂蜜。

## 核心数字

| 核心数字 | 页面显示值 | 复现代码原始值 |
|---|---|---|
| 步数 · 随机 → 学习后（最短 18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率超过 90% 的学习回合 | **259 次** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 如果 B · 前往大蜂蜜的比例，普通 → 好奇的果蝇 | **0% → 100%** | 0.0 → 1.0 |

其他：首次尝到蜂蜜的回合 108 · 137 · 142 · 125 · 138 → 平均 130 · 学习后位置价值 V 出发 0.302 · 蛛网孔洞 0.596

## 段落（第 0 段漫画 + 10 段，台词 41 句 + 漫画 4 格）

| # | 段落 | 场景 |
|---|---|---|
| 0 | 漫画中的情况 | 漫画 4 格（博士藏蜂蜜 → 果蝇被蛛网粘住 → 空算盘 → 坐标网格） |
| 1 | 开场：不给答案，只给蜂蜜 | **3D** 最初的飞行（灰色，蛛网）→ 学习后的飞行（金色，18 步） |
| 2 | 状态空间与奖励 | **3D** 三个轴 = 位置，行动6个方向，奖励，Q表2,058个 |
| 3 | 回合与累计奖励 | **3D** 随机飞行五次 + 折扣率 γ 曲线 |
| 4 | 价值 V：彩色云 | **3D** 用位置价值为 343 处着色的云 |
| 5 | Q 学习：箭头田 | **3D** 学习 0~600 次快照中的最优动作箭头 |
| 6 | 探索：两个“如果” | 如果 A 的 ε 柱状图 + **3D** 如果 B 停留在小蜂蜜的轨迹 vs 好奇的果蝇 |
| 7 | 学得好吗？ | 步数与蜂蜜到达率学习曲线 |
| 8 | 年表 | 贝尔曼 1957 · 萨顿 1988 · 沃特金斯 1989 · 沃特金斯·达扬 1992 · 萨顿·巴托 1998 |
| 9 | 代码与结果 | 结果表，每行高亮对应代码 |
| 10 | 总结与代价 | 最初与学习后并列，代价，通关事件 |

## 重新制作

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

封面、漫画 4 格、如果卡片 3 张与缩略图为 Genspark 16 位像素画（2026-11-29，提示词 `docs/genspark_prompts.md`，角色原版 `docs/refs/`）。`cover.py` 在已有图片时不会覆盖。

## 文件夹

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出处

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 图：角色包 fruitfly-lab-expressions。

---
文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 · EP.10 — 正解の代わりにハチミツひと滴

> 教師あり学習（EP.07、正解あり）→ 教師なし学習（EP.09、正解なし）→ **強化学習（正解の代わりに報酬）**。ショウジョウバエがX1・X2・X3の3軸の格子空間を飛び、誰も正解を教えなくても、報酬だけでハチミツへの道を学びます。

- ページ：`index.html`（GitHub Pages、1ファイル） → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html
- 登場人物：助手ハル · ショウジョウバエ研究員（エージェント、自ら飛んで試行錯誤） · アバボット（Q表の記録係） · 博士（マンガ、ハチミツを隠した出題者） · 未公開の仲間X1・X2・X3（シルエット）は3軸の持ち主
- 問い：**正解がなく報酬だけを受け取っても、道を学べるだろうか？**

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 実験の世界

| 項目 | 値 |
|---|---|
| 空間 | 7 × 7 × 7の格子点343か所。X1 = x、X2 = y（高さ）、X3 = z |
| 出発 · ハチミツ | (0, 0, 0) → (6, 6, 6)、最短18歩 |
| 行動 | x・y・zの方向に±1（6種類）、壁にぶつかればその場にとどまる |
| 報酬 | ハチミツ +1（終わり）· クモの巣 −1（終わり）· 1歩 −0.01 |
| クモの巣 | x = 3の面全体、穴ひとつ (3, 5, 1) |
| 学習 | 表形式Q学習、α 0.5 · γ 0.95、600回、シード0〜4 |

## 最初の実行結果（5シードの平均、`tools/experiment.py`）

| 何 | 値 |
|---|---|
| ランダムな飛行 | 平均35.9歩で終わり、200回中ハチミツ到達0%、クモの巣に引っかかる100% |
| Q学習後（ε 0） | 平均 **18.0歩**（最短と同じ）、成功 **100%** |
| 直近20回の成功率が初めて90%を超えた回 | 230 · 290 · 278 · 261 · 237 → 平均 **259.2回** |
| εごとの最後100回の平均累積報酬（学習中） | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## 2つの「もし」（6番目のパート「探索」）

**「もし」A — ハチミツがひとつだけの世界**（上の表）。Qを0から開始すると、1歩ごとに−0.01のため、まだ行っていない道（0）が行った道より良く見え、ショウジョウバエは自然と動き回ります。そのため ε 0が最も良く、でたらめに動くεは学習中に点数を下げる代償になります。

**「もし」B — 出発から2歩の横 (1, 1, 0) に小さなハチミツ +0.2（着いたら終わり）**。大きなハチミツの値（約0.30）は小さなハチミツ（約0.18）より大きいのですが、小さなハチミツを先に味わったショウジョウバエはそこに留まってしまいます。

| ショウジョウバエ | Qの初期値 | ε | 学習後に大きなハチミツへ行く割合 | 大きなハチミツを初めて見つけた回（シード0〜4） |
|---|---|---|---|---|
| 普通 | 0 | 0 | **0%** | 見つからず |
| 普通 | 0 | 0.1 | 0% | 見つからず |
| 普通 | 0 | 0.5 | 0% | 見つからず |
| 好奇心 | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111（平均88.4） |

でたらめな動き（ε）だけでは、クモの巣の穴の向こうまで届きませんでした。「分からない場所には良いものがあるはず」と期待を高く始めたショウジョウバエ（楽観的初期値）だけが、大きなハチミツを見つけました。

## 要の数字

| 要の数字 | 画面の値 | 再現コードの元の値 |
|---|---|---|
| 歩数 · ランダム → 学習後（最短18） | **35.9 → 18.0** | 35.9 → 18.0 |
| 成功率90%を超えた学習の回 | **259回** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| 「もし」B · 大きなハチミツへ行く割合、普通 → 好奇心のあるショウジョウバエ | **0% → 100%** | 0.0 → 1.0 |

その他：ハチミツを初めて味わった回 108 · 137 · 142 · 125 · 138 → 平均130 · 学習後の場所の価値V 出発 0.302 · クモの巣の穴 0.596

## パート（0番のマンガ + 10個、セリフ41個 + マンガ4）

| # | パート | 場面 |
|---|---|---|
| 0 | マンガで見る状況 | マンガ4コマ（博士がハチミツを隠す → クモの巣に引っかかるショウジョウバエ → 空のそろばん → 座標格子） |
| 1 | 導入：正解の代わりにハチミツ | **3D** 最初の飛行（灰色、クモの巣）→ 学習後の飛行（金色、18歩） |
| 2 | 状態空間と報酬 | **3D** 3軸 = 位置、行動6方向、報酬、Q表2,058個 |
| 3 | エピソードと累積報酬 | **3D** ランダムな飛行5回 + 割引率γの曲線 |
| 4 | 価値V：色の雲 | **3D** 343か所を価値で塗った雲 |
| 5 | Q学習：矢印の畑 | **3D** 学習0〜600回のスナップショットの最善行動の矢印 |
| 6 | 探索：2つの「もし」 | 「もし」Aのεの棒 + **3D** 「もし」B 小さなハチミツにとどまった軌跡 vs 好奇心のあるショウジョウバエ |
| 7 | ちゃんと学べたかな？ | 歩数・ハチミツ到達割合の学習曲線 |
| 8 | 年表 | ベルマン1957 · サットン1988 · ワトキンス1989 · ワトキンス・ダヤン1992 · サットン・バルトー1998 |
| 9 | コードと結果 | 結果表、行ごとにコードを強調 |
| 10 | まとめと代償 | 最初 と 学習後 を並べる、代償、クリアのイベント |

## 作り直す

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

表紙・マンガ4コマ・「もし」カード3枚・サムネイルはGenspark 16ビットのピクセルアートです（2026-11-29、指示文 `docs/genspark_prompts.md`、キャラクターの正本 `docs/refs/`）。`cover.py` は絵があれば上書きしません。

## フォルダ

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## 出典

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). 絵：キャラクターパック fruitfly-lab-expressions.

---
文 · 安相善（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi · EP.10 — shakar oʻrniga asal tomchisi

> Nazoratli oʻrganish (EP.07, javob bor) → nazoratsiz oʻrganish (EP.09, javob yoʻq) → **mustahkamlovchi oʻrganish (javob oʻrniga mukofot)**. Ari X1·X2·X3 uch oʻqli panjara fazosida uchadi va hech kim javobni aytmasa ham faqat mukofotlar bilan asal yoʻlini oʻrganadi.

- Sahifa: `index.html` (GitHub Pages, bitta fayl) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html
- Ishtirokchilar: yordamchi Haru · ari tadqiqotchisi (agent, oʻzi uchib xato-tuzatish orqali oʻrganadi) · AbaBot (Q-jadval yozuvchisi) · doktor (komiks, asalni yashirgan tuzuvchi) · hali ochilmagan X1·X2·X3 (siluet) — uch oʻqning egalari
- Savol: **Javobsiz, faqat mukofot bilan ham yoʻlni oʻrganish mumkinmi?**

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki oʻng pastki 🌐 bannerdan tanlanadi. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tajriba dunyosi

| Element | Qiymat |
|---|---|
| Fazo | 7 × 7 × 7 panjara nuqtasi, 343 joy. X1 = x, X2 = y (balandlik), X3 = z |
| Boshlanish · asal | (0, 0, 0) → (6, 6, 6), eng qisqa 18 qadam |
| Harakat | x·y·z boʻylab ±1 (6 xil), devorga urilsa joyida qoladi |
| Mukofot | Asal +1 (tugash) · oʻrgimchak toʻri −1 (tugash) · bir qadam −0.01 |
| Oʻrgimchak toʻri | Butun x = 3 tekisligi, bitta teshik (3, 5, 1) |
| Oʻrganish | Jadval usulidagi Q-oʻrganish, α 0.5 · γ 0.95, 600 marta, urugʻ 0–4 |

## Birinchi ishga tushirish natijasi (besh urugʻ oʻrtachasi, `tools/experiment.py`)

| Nima | Qiymat |
|---|---|
| Tasodifiy uchish | Oʻrtacha 35.9 qadamda tugaydi, 200 tadan asal 0%, oʻrgimchak toʻriga ilinish 100% |
| Q-oʻrganishdan keyin (ε 0) | Oʻrtacha **18.0 qadam** (eng qisqa bilan teng), muvaffaqiyat **100%** |
| Oxirgi 20 uchishdagi muvaffaqiyat birinchi marta 90% dan oshgan uchish | 230 · 290 · 278 · 261 · 237 → oʻrtacha **259.2 marta** |
| ε boʻyicha oxirgi 100 ta oʻrtacha yigʻilgan mukofot (oʻrganish davomida) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Ikki «agar» (6-qism «tadqiqot»)

**Agar A — faqat bitta asal boʻlgan dunyo** (yuqoridagi jadval). Q ni 0 dan boshlasak, har qadamda −0.01 boʻlgani uchun hali bormagan yoʻl (0) bordan yaxshi koʻrinib, ari oʻzi aylanadi. Shuning uchun ε 0 eng yaxshi, tasodifiy harakat qilgan ε esa oʻrganish davomida ballni kamaytiradi.

**Agar B — boshlanishdan ikki qadam narida (1, 1, 0) kichik asal +0.2 (yetganda tugaydi)**. Katta asalning qiymati (taxminan 0.30) kichik asalnikidan (taxminan 0.18) katta, ammo kichik asalni birinchi tatigan ari oʻsha yerda qolib ketadi.

| Pashsha | Q boshlangʻich qiymati | ε | Oʻrganishdan keyin katta asalga borish ulushi | Katta asalni birinchi topgan uchish (urugʻ 0–4) |
|---|---|---|---|---|
| Oddiy | 0 | 0 | **0%** | Topilmadi |
| Oddiy | 0 | 0.1 | 0% | Topilmadi |
| Oddiy | 0 | 0.5 | 0% | Topilmadi |
| Qiziquvchan | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (oʻrtacha 88.4) |

Faqat tasodifiy harakat (ε) bilan oʻrgimchak toʻri teshigidan narigi tomonga yetib boʻlmadi. «Noma'lum joyda yaxshi narsa bor» deb boshlangʻich qiymatni yuqori qoʻygan ari (optimistik boshlangʻich qiymat) faqat katta asalni topdi.

## Asosiy raqamlar

| Asosiy raqamlar | Ekrandagi qiymat | Takrorlash kodidagi asl qiymat |
|---|---|---|
| Qadamlar soni · tasodifiy → oʻrganishdan keyin (eng qisqa 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| 90% dan oshgan oʻrganish uchishi | **259 marta** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Agar B · katta asalga borish ulushi, oddiy → qiziquvchan ari | **0% → 100%** | 0.0 → 1.0 |

Boshqa: asalni birinchi tatgan uchish 108 · 137 · 142 · 125 · 138 → oʻrtacha 130 · oʻrganishdan keyingi joy qiymati V: boshlanish 0.302 · oʻrgimchak toʻri teshigi 0.596

## Qismlar (0-komiks + 10 ta, replika 41 ta + komiks 4)

| # | Qism | Sahna |
|---|---|---|
| 0 | Komikslarda vaziyat | 4 komiks kadr (doktor asalni yashiradi → oʻrgimchak toʻriga ilingan ari → boʻsh hisobchot → koordinata panjarasi) |
| 1 | Kirish: javobsiz, asal bilan | **3D** Birinchi uchish (kulrang, oʻrgimchak toʻri) → oʻrganishdan keyingi uchish (oltin, 18 qadam) |
| 2 | Holat fazosi va mukofot | **3D** Uchta oʻq = joy, 6 ta harakat yoʻnalishi, mukofot, 2 058 ta Q-jadval raqami |
| 3 | Epizod va yigʻilgan mukofot | **3D** Beshta tasodifiy uchish + chegirma koeffitsienti γ egri chizigʻi |
| 4 | Qiymat V: rangli bulut | **3D** 343 joyni qiymat boʻyicha boʻyagan bulut |
| 5 | Q-oʻrganish: oʻqli dala | **3D** 0–600 marta oʻrganish suratlaridagi eng yaxshi harakat oʻqlari |
| 6 | Tadqiqot: ikki «agar» | Agar A ε ustunlari + **3D** agar B kichik asalda qolgan iz va qiziquvchan ari |
| 7 | Yaxshi oʻrgandimmi? | Qadamlar va asalga yetish ulushi egri chizigʻi |
| 8 | Xronologiya | Bellman 1957 · Sutton 1988 · Vatkins 1989 · Vatkins–Dayan 1992 · Sutton–Barto 1998 |
| 9 | Kod va natija | Natijalar jadvali, har qator kodi ajratib koʻrsatilgan |
| 10 | Xulosa va narx | Birinchi va oʻrganishdan keyingi uchish yonma-yon, narx, yakuniy hodisa |

## Qayta yaratish

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Muqova, 4 komiks kadr, 3 «agar» kartasi va miniatyura — Genspark 16-bit piksel rasmi (2026-11-29, buyruq `docs/genspark_prompts.md`, belgi asl nusxalari `docs/refs/`). `cover.py` rasm bor boʻlsa uni qayta yozmaydi.

## Papka

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Manba

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Rasmlar: belgilar toʻplami fruitfly-lab-expressions.

---
Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория ассистента Ха-ру · EP.10 — не эталон, а капля мёда

> Обучение с учителем (EP.07, есть ответы) → обучение без учителя (EP.09, ответов нет) → **обучение с подкреплением (вместо ответа — награда)**. Дрозофила летает по решётке трёх осей X1·X2·X3, и даже без подсказок ответов учится находить мёд только по наградам.

- Страница: `index.html` (GitHub Pages, один файл) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html
- Действующие лица: ассистент Ха-ру · дрозофила-исследователь (агент, учится методом проб и ошибок) · АбаБот (ведёт таблицу Q) · Доктор (комикс, спрятал мёд) · X1–X3 (ещё не открытые члены команды, хозяева трёх осей)
- Вопрос: **можно ли научиться находить путь, получая только награды, без правильных ответов?**

## Язык

Эта серия доступна на корейском оригинале и на шести других языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Если вы зашли по адресу перевода, страница открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` (или другой код).
- Файлы версий языков имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Экспериментальный мир

| Пункт | Значение |
|---|---|
| Пространство | Сетка 7 × 7 × 7 точек: 343 клетки. X1 = x, X2 = y (высота), X3 = z |
| Старт · мёд | (0, 0, 0) → (6, 6, 6), минимум 18 шагов |
| Действия | ±1 по осям x, y, z (6 вариантов), в стену — остаётся на месте |
| Награды | мёд +1 (конец) · паутина −1 (конец) · шаг −0.01 |
| Паутина | вся плоскость x = 3, одна дыра (3, 5, 1) |
| Обучение | Табличное Q-обучение, α 0.5 · γ 0.95, 600 эпизодов, сиды 0–4 |

## Первые результаты (среднее по 5 сидам, `tools/experiment.py`)

| Что | Значение |
|---|---|
| Полёт наугад | в среднем 35.9 шага до конца, из 200 полётов мёд 0%, паутина 100% |
| После обучения Q-обучения (ε 0) | в среднем **18.0 шагов** (как минимум), успех **100%** |
| Полёт, на котором успех за последние 20 полётов впервые превысил 90% | 230 · 290 · 278 · 261 · 237 → в среднем **259.2 полёта** |
| Средняя суммарная награда по ε за последние 100 полётов (при обучении) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Два «а что если» (часть 6 «Исследование»)

**Что если A — мир с одним мёдом** (таблица выше). Если Q стартует с 0, при шаге −0.01 непроверенный путь (0) кажется лучше пройденного, и дрозофила сама бродит. Поэтому ε 0 лучше всего, а случайные движения при ε — это потеря очков во время обучения.

**Что если B — маленький мёд +0.2 в двух шагах от старта (1, 1, 0), после него эпизод заканчивается**. Ценность большого мёда (около 0.30) выше маленького (около 0.18), но дрозофила, попробовавшая маленький мёд первой, остаётся рядом с ним.

| Дрозофила | Стартовое значение Q | ε | Доля движения к большому мёду после обучения | Полёт, на котором впервые найден большой мёд (сиды 0–4) |
|---|---|---|---|---|
| обычная | 0 | 0 | **0%** | не найден |
| обычная | 0 | 0.1 | 0% | не найден |
| обычная | 0 | 0.5 | 0% | не найден |
| любопытная | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (в среднем 88.4) |

Одних случайных движений (ε) не хватило, чтобы перелететь через дыру в паутине. Только дрозофила, которая начала с высоких ожиданий «в неизвестном есть что-то хорошее» (оптимистичная инициализация), нашла большой мёд.

## Ключевые числа

| Ключевые числа | Значение на экране | Исходное значение кода |
|---|---|---|
| Число шагов · наугад → после обучения (минимум 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Полёт обучения, на котором успех впервые превысил 90% | **259** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Что если B · доля движения к большому мёду, обычная → любопытная дрозофила | **0% → 100%** | 0.0 → 1.0 |

Прочее: полёты, на которых впервые найден мёд — 108 · 137 · 142 · 125 · 138 → в среднем 130 · ценность клетки V после обучения: старт 0.302 · клетка у дыры 0.596

## Части (часть 0 — комикс + 10 частей, 41 реплика + 4 кадра комикса)

| # | Часть | Сцена |
|---|---|---|
| 0 | Ситуация в комиксе | Комикс из 4 кадров (Доктор прячет мёд → дрозофила застряла в паутине → пустые счёты → координатная сетка) |
| 1 | Вступление: не эталон, а мёд | **3D** первый полёт (серый, паутина) → полёт после обучения (золотой, 18 шагов) |
| 2 | Пространство состояний и награды | **3D**: три оси = положение, шесть действий, награда, таблица Q из 2 058 чисел |
| 3 | Эпизоды и суммарная награда | **3D** пять полётов наугад + кривая коэффициента дисконтирования γ |
| 4 | Ценность V: облако цветов | **3D** 343 клетки, окрашенные ценностью |
| 5 | Q-обучение: поле стрелок | **3D** стрелки лучших действий на снимках обучения 0–600 полётов |
| 6 | Исследование: два «а что если» | Полоски ε для «что если A» + **3D** «что если B»: след застрявшей на маленьком мёде обычной дрозофилы и любопытной |
| 7 | Ты хорошо выучила? | Кривые обучения: число шагов и доля прилётов к мёду |
| 8 | Хронология | Беллман 1957 · Саттон 1988 · Уоткинс 1989 · Уоткинс и Даян 1992 · Саттон и Барто 1998 |
| 9 | Код и результаты | Таблица результатов, код подсвечен по строкам |
| 10 | Итоги и цена | Рядом первый полёт и полёт после обучения, цена, финишное событие |

## Как воссоздать

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Обложка, комикс из 4 кадров, 3 карточки «что если» и миниатюра — иллюстрации в 16-битном пиксель-арте от Genspark (2026-11-29, инструкции `docs/genspark_prompts.md`, эталон персонажей `docs/refs/`). `cover.py` не перезаписывает существующие изображения.

## Папка

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Источник

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Рисунки: набор персонажей fruitfly-lab-expressions.

---
Текст · Ан Сансун (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru · EP.10 — Không đáp án, chỉ một giọt mật ong

> Học có giám sát (EP.07, có đáp án) → Học không giám sát (EP.09, không đáp án) → **Học tăng cường (phần thưởng thay cho đáp án)**. Ruồi giấm bay trong không gian lưới ba trục X1·X2·X3, và dù không ai chỉ đáp án, nó vẫn học đường đến mật ong chỉ bằng phần thưởng.

- Trang: `index.html` (GitHub Pages, một tệp) → https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html
- Nhân vật: trợ lý Haru · ruồi giấm nghiên cứu viên (tác nhân, tự bay và thử sai) · AbaBot (ghi bảng Q) · Tiến sĩ (truyện tranh, người ra đề giấu mật ong) · các thành viên chưa công bố X1·X2·X3 (bóng) là chủ của ba trục
- Câu hỏi: **Chỉ nhận phần thưởng mà không có đáp án, có học được đường đi không?**

## Ngôn ngữ

Bộ này có bản gốc tiếng Hàn và sáu bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở ô 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_reinforcement_learning_01_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Thế giới thí nghiệm

| Mục | Giá trị |
|---|---|
| Không gian | Lưới 7 × 7 × 7 gồm 343 điểm. X1 = x, X2 = y (độ cao), X3 = z |
| Xuất phát · mật ong | (0, 0, 0) → (6, 6, 6), ngắn nhất 18 bước |
| Hành động | ±1 theo hướng x·y·z (6 loại), đụng tường thì đứng yên |
| Phần thưởng | Mật ong +1 (kết thúc) · mạng nhện −1 (kết thúc) · mỗi bước −0.01 |
| Mạng nhện | Toàn bộ mặt phẳng x = 3, một lỗ duy nhất (3, 5, 1) |
| Học | Q-learning bảng, α 0.5 · γ 0.95, 600 lượt, seed 0~4 |

## Kết quả chạy đầu tiên (trung bình 5 seed, `tools/experiment.py`)

| Gì | Giá trị |
|---|---|
| Bay ngẫu nhiên | Trung bình 35.9 bước thì kết thúc, trong 200 lần mật ong đến 0%, vướng mạng nhện 100% |
| Sau học Q-learning (ε 0) | Trung bình **18.0 bước** (bằng mức ngắn nhất), thành công **100%** |
| Lần mà tỉ lệ thành công 20 lần gần nhất lần đầu vượt 90% | 230 · 290 · 278 · 261 · 237 → trung bình **259.2 lần** |
| Phần thưởng tích lũy trung bình 100 lần cuối theo ε (khi học) | ε 0: 0.830 · ε 0.1: 0.556 · ε 0.5: −1.207 |

## Hai 'giả thiết' (phần 6 'Thăm dò')

**Giả thiết A — thế giới chỉ có một mật ong** (bảng trên). Khi bắt đầu Q từ 0, mỗi bước −0.01 nên đường chưa đi (0) trông tốt hơn đường đã đi, ruồi tự đi thăm dò. Vì vậy ε 0 tốt nhất, còn đi ngẫu nhiên theo ε là cái giá làm giảm điểm khi học.

**Giả thiết B — mật nhỏ +0.2 đặt cách xuất phát hai bước ở (1, 1, 0) (đến là kết thúc)**. Giá trị mật lớn (khoảng 0.30) lớn hơn mật nhỏ (khoảng 0.18), nhưng ruồi đã nếm mật nhỏ trước sẽ đứng lại đó.

| Ruồi giấm | Giá trị bắt đầu của Q | ε | Tỉ lệ đi đến mật lớn sau khi học | Lần đầu tìm thấy mật lớn (seed 0~4) |
|---|---|---|---|---|
| Thường | 0 | 0 | **0%** | Không tìm thấy |
| Thường | 0 | 0.1 | 0% | Không tìm thấy |
| Thường | 0 | 0.5 | 0% | Không tìm thấy |
| Tò mò | **0.5** | 0 | **100%** | 78 · 63 · 106 · 84 · 111 (trung bình 88.4) |

Chỉ bằng di chuyển ngẫu nhiên (ε) thì không vượt được qua lỗ mạng nhện, chỉ có ruồi bắt đầu với kỳ vọng cao (khởi tạo lạc quan) "chỗ chưa biết chắc có thứ tốt" mới tìm được mật lớn.

## Con số cốt lõi

| Con số cốt lõi | Giá trị trên màn hình | Giá trị gốc của mã tái lập |
|---|---|---|
| Số bước · ngẫu nhiên → sau học (ngắn nhất 18) | **35.9 → 18.0** | 35.9 → 18.0 |
| Lần học mà tỉ lệ thành công vượt 90% | **259 lần** | 230 · 290 · 278 · 261 · 237 → 259.2 |
| Giả thiết B · tỉ lệ đi đến mật lớn, ruồi thường → ruồi tò mò | **0% → 100%** | 0.0 → 1.0 |

Khác: lần đầu nếm mật 108 · 137 · 142 · 125 · 138 → trung bình 130 · giá trị ô sau học V xuất phát 0.302 · lỗ mạng nhện 0.596

## Phần (truyện 0 + 10 phần, 41 câu thoại + truyện 4)

| # | Phần | Cảnh |
|---|---|---|
| 0 | Tình huống bằng truyện tranh | Truyện 4 khung (Tiến sĩ giấu mật → ruồi vướng mạng nhện → bảng tính trống → lưới tọa độ) |
| 1 | Mở đầu: không đáp án, chỉ mật ong | **3D** Lần bay đầu (xám, mạng nhện) → lần bay sau khi học (vàng, 18 bước) |
| 2 | Không gian trạng thái và phần thưởng | **3D** ba trục = vị trí, 6 hướng hành động, phần thưởng, bảng Q 2.058 ô |
| 3 | Tập và phần thưởng tích lũy | **3D** Năm lần bay ngẫu nhiên + đường cong chiết khấu γ |
| 4 | Giá trị V: đám mây màu | **3D** Đám mây tô 343 ô theo giá trị ô |
| 5 | Q-learning: bãi mũi tên | **3D** Mũi tên hành động tốt nhất ở ảnh chụp lần 0~600 |
| 6 | Thăm dò: hai giả thiết | Thanh ε giả thiết A + **3D** vệt ở mật nhỏ giả thiết B: ruồi thường so với ruồi tò mò |
| 7 | Đã học tốt chưa? | Đường cong học: số bước và tỉ lệ đến mật ong |
| 8 | Dòng thời gian | Bellman 1957 · Sutton 1988 · Watkins 1989 · Watkins·Dayan 1992 · Sutton·Barto 1998 |
| 9 | Mã và kết quả | Bảng kết quả, làm sáng mã tương ứng từng dòng |
| 10 | Tổng kết và cái giá | Đặt cạnh nhau lần đầu và sau học, cái giá, sự kiện hoàn thành |

## Làm lại

```
git clone https://github.com/adminmrobo/fruitfly-lab-expressions ../fruitfly-lab-expressions
python3 tools/experiment.py     # data/rl_run.json (두 번 실행해 같은 파일)
python3 tools/sprites.py        # data/sprites.json
python3 tools/write_lines.py    # 대사·표정·만화 (길이·숫자·금지 표현 점검)
python3 tools/cover.py          # (그림이 없을 때만) 임시 표지·썸네일
python3 tools/build_page.py     # index.html
```

Bìa, truyện 4 khung, 3 thẻ giả thiết và ảnh thu nhỏ là tranh pixel 16-bit từ Genspark (2026-11-29, chỉ dẫn `docs/genspark_prompts.md`, bản chuẩn nhân vật `docs/refs/`). `cover.py` không ghi đè khi đã có tranh.

## Thư mục

```
data/rl_run.json      실험 기록: 학습 곡선, Q표 스냅숏(V·최선 행동), 첫 비행·학습 뒤 비행 자취, 만약 B 결과·자취
docs/genspark_prompts.md   Genspark 그림 지시문 9장(표지·만화 4·만약 카드 3·홈 썸네일), 파일별 완성본은 docs/genspark_prompts/
index.html            완성 페이지 (한 파일)
images/               표지·썸네일·만약 카드 3장, comic/ 만화 4장 (Genspark)
tools/                scenes.js 장면 · page_template.html 틀 · comic.js · end.js · build_page.py · write_lines.py · sprites.py · cover.py
tools/experiment.py   실험 재현 (시드 고정, 두 번 실행해 같은 파일 확인)
```

## Nguồn

Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins & Dayan 1992 (Q-learning) · Sutton & Barto 1998 (Reinforcement Learning: An Introduction). Hình: bộ nhân vật fruitfly-lab-expressions.

---
Văn · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0
