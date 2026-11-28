"""index.html 만들기 — 틀에 실험 데이터·대사·그림·장면 코드를 넣는다.

순서 (저장소 맨 위 폴더에서)
  1) python3 tools/experiment.py      # data/rl_run.json (시드 0~4)
  2) python3 tools/sprites.py         # 캐릭터 팩 → data/sprites.json (../fruitfly-lab-expressions 필요)
  3) python3 tools/write_lines.py     # data/haru_lines.json · haru_exp.json · comic.json (대사 점검 포함)
  4) python3 tools/cover.py           # 임시 표지·썸네일 (Genspark 그림이 오면 같은 이름으로 바꿈)
  5) python3 tools/build_page.py      # index.html
"""
import json, os

run = json.load(open("data/rl_run.json", encoding="utf-8"))
K, WB = run["key"], run["world_b"]
f3 = lambda v: f"{v:.3f}"
mean = lambda a: sum(a) / len(a)
pct = lambda v: f"{round(v * 100)}%"
dj = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
cur = next(c for c in WB["cases"] if c["case"] == "curious")
eps = {e["eps"]: e["last100_return"] for e in K["eps_compare"]}
fh = mean(K["first_honey_episode"])
c90 = K["first_90pct_episode_mean"]

s = open("tools/page_template.html", encoding="utf-8").read()
IFIMG = [n if os.path.exists(f"images/{n}.webp") else None for n in ("if_a", "if_b_trap", "if_b_curious")]   # 6번 파트 만약 카드
s = s.replace("__SCENES__", f"const IFIMG={json.dumps(IFIMG)};\n" + open("tools/scenes.js", encoding="utf-8").read())
s = s.replace("__HARU__", open("data/sprites.json", encoding="utf-8").read())
s = s.replace("__DATA__", dj(run))

CODE = [
    ["Q = np.zeros((343, 6))", "# 주판봇의 빈 주판 (2,058개)"],
    ["s = (0, 0, 0)", "# 출발 자리"],
    ["a = randint(6) if rand() < eps else argmax(Q[s])", "# ε: 제멋대로 날 비율"],
    ["s2, r, done = fly(s, a)", "# 꿀 +1 · 거미줄 −1 · 걸음 −0.01"],
    ["target = r if done else r + 0.95 * Q[s2].max()", "# 벨만 식"],
    ["Q[s, a] += 0.5 * (target - Q[s, a])", "# 주판알 한 줄 고침"],
    ["V = Q.max(axis=1)", "# 색 구름"],
    ["policy = Q.argmax(axis=1)", "# 화살표 밭"],
    ["Q = np.full((343, 6), 0.5)", "# 만약 B: 호기심 초파리"],
    ["steps = test(policy)", f"# {K['learned_steps']}걸음 · 꿀 {pct(K['learned_success'])}"],
]
s = s.replace("__CODE__", dj(CODE))
s = s.replace("__CODEBY__", dj({9: [[1, 2, 3, 4, 10], [3, 9], list(range(1, 11))]}))

ALT = [
    f"7×7×7 격자 상자 가운데 x1 = 3에 거미줄 벽이 있고 구멍은 (3, 5, 1) 하나입니다. 처음 비행은 거미줄에 걸리고, 학습 뒤엔 출발 (0, 0, 0)에서 꿀 (6, 6, 6)까지 {len(run['paths']['learned']) - 1}걸음에 닿습니다.",
    "세 축 x1·x2(높이)·x3이 초파리의 위치입니다. 행동은 ±x1·±x2·±x3 여섯 가지, 꿀 +1·거미줄 −1·한 걸음 −0.01. Q표는 343곳 × 6방향 = 2,058개 숫자입니다.",
    f"무작위 비행 다섯 번의 자취가 모두 거미줄에서 끝납니다(200번 평균 {K['random_steps']}걸음, 꿀 {pct(K['random_success'])}). 이어서 d걸음 떨어진 꿀의 값 0.95^(d−1)과 0.5^(d−1) 곡선.",
    "격자 343곳을 자리 값 V로 칠한 색 구름. 학습 전엔 모두 0, 600번 뒤엔 꿀에 가까울수록 금색입니다.",
    "학습 0·10·25·50·100·200·400·600회의 최선 행동을 화살표로 그린 밭. 회차가 늘수록 화살표가 늘고 구멍과 꿀 쪽으로 정렬됩니다.",
    f"만약 A: ε 0 / 0.1 / 0.5의 마지막 100회 평균 누적 보상 {f3(eps[0.0])} / {f3(eps[0.1])} / {f3(eps[0.5])}. 만약 B: 출발 옆 작은 꿀(+0.2)에서 보통 초파리는 ε와 상관없이 큰 꿀 0%, 호기심 초파리는 {pct(cur['big_honey_rate'])}(처음 찾은 회차 평균 {mean(cur['first_found']):.1f}).",
    f"회차별 걸음 수가 최단 18로 줄어드는 곡선과 꿀 도착 비율 곡선. 처음 꿀 평균 {fh:.0f}회, 90% 넘김 평균 {round(c90)}회.",
    "연표: 벨만 1957 (동적 계획법), 서튼 1988 (시간차 학습), 왓킨스 1989 (Q-러닝), 왓킨스·다얀 1992, 서튼·바르토 1998 (교과서).",
    "결과 표: 무작위 비행, 학습 뒤, 처음 꿀·90%, 만약 A ε 비교, 만약 B 보통·호기심 초파리.",
    "처음 비행과 학습 뒤 비행을 나란히 놓고, 핵심 숫자 셋과 대가(헤맨 횟수, 작은 꿀 하나가 바꾼 길)를 정리합니다.",
]
s = s.replace("__ALT__", dj(ALT))

NOTE = (f"하루·초파리·주판봇·박사·X1~X3 그림: 캐릭터 팩 <a href=\"https://adminmrobo.github.io/fruitfly-lab-expressions/\">fruitfly-lab-expressions</a>(X1~X3는 아직 공개 전이라 실루엣). "
        f"모든 숫자는 <code>tools/experiment.py</code>(시드 0~4, 표 방식 Q-러닝 α 0.5 · γ 0.95 · 600회)를 실행한 결과입니다"
        f"(무작위 {K['random_steps']} → 학습 뒤 {K['learned_steps']}걸음 · 90% 넘김 평균 {round(c90)}회 · 만약 B 호기심 초파리 {pct(cur['big_honey_rate'])}). "
        "꿀·거미줄 세계는 설명을 위해 만든 예시 세계입니다.")
s = s.replace("__NOTE__", NOTE)
FOOT = ("세 편 묶음: <a href=\"https://adminmrobo.github.io/haru_3d_classic_learning_model_01_lab/\">EP.07 지도학습</a> → <a href=\"https://adminmrobo.github.io/haru_3d_unsupervised_learning_01_lab/\">EP.09 비지도학습</a> → EP.10 강화학습. 세계와 숫자는 이 저장소의 재현 코드로 새로 만들었습니다.\n"
        "  · 연표: Bellman 1957 (Dynamic Programming) · Sutton 1988 (Learning to Predict by the Methods of Temporal Differences) · Watkins 1989 (Learning from Delayed Rewards, PhD thesis) · Watkins &amp; Dayan 1992 (Q-learning) · Sutton &amp; Barto 1998 (Reinforcement Learning: An Introduction)")
s = s.replace("__FOOT__", FOOT)

lines = json.load(open("data/haru_lines.json", encoding="utf-8"))
comic = json.load(open("data/comic.json", encoding="utf-8"))            # 0번 파트: 만화로 보는 상황
lines = [{"t": comic["t"], "code": [], "lines": [[x, x] for x in comic["lines"]]}] + lines
exp = [comic["exp"]] + json.load(open("data/haru_exp.json", encoding="utf-8"))
comic["img"] = [x if os.path.exists(f"images/comic/{x}.webp") else None for x in comic["img"]]   # 아직 없는 그림은 표지로 대신
head = (f"const COMIC={json.dumps({k: comic[k] for k in ('img', 'faces', 'alt')}, ensure_ascii=False)},"
        f"COMIC_BASE='images/comic/',COVER_SRC='images/cover.webp';\n")
s = s.replace("__COMIC__", head + open("tools/comic.js", encoding="utf-8").read())
s = s.replace("__EXP__", json.dumps(exp))

cards = [
    {"name": "무작위 비행", "val": f"{K['random_steps']}걸음", "note": f"꿀 {pct(K['random_success'])} · 거미줄 {pct(K['random_web'])}", "col": "plain"},
    {"name": "학습 뒤", "val": f"{K['learned_steps']}걸음", "note": "최단 18 · 꿀 100%", "col": "sum"},
    {"name": "처음 꿀", "val": f"{fh:.0f}회", "note": "시드 5개 평균", "col": "drop"},
    {"name": "90% 넘김", "val": f"{round(c90)}회", "note": "최근 20회 성공률", "col": "drop"},
    {"name": "만약 A", "val": f"ε 0 · {f3(eps[0.0])}", "note": "학습 중 평균 누적 보상", "col": "cyan"},
    {"name": "만약 B", "val": f"0% → {pct(cur['big_honey_rate'])}", "note": "보통 → 호기심 초파리", "col": "vio"},
]
lab = "https://adminmrobo.github.io/ahn_boat_lab_town/haru3d.html"
end = {"title": "EP.10 CLEAR!", "sub": "정답 대신 꿀 · 날아 보고, 적고, 고치기 · 장면 다섯을 모두 봤어요", "cards": cards,
       "line": "완주! 정답 없이 꿀 한 방울만으로 길을 배웠어요. 주판봇, 초파리, X1, X2, X3 모두 고마워요!",
       "links": [["↺ 처음부터", ""], ["EP.09 비지도학습 ↗", "https://adminmrobo.github.io/haru_3d_unsupervised_learning_01_lab/"], ["2층 실험실 ↗", lab]],
       "alt": f"EP.10 클리어: 무작위 {K['random_steps']}걸음 → 학습 뒤 {K['learned_steps']}걸음, 처음 꿀 {fh:.0f}회, 90% 넘김 {round(c90)}회, 만약 A ε 0 {f3(eps[0.0])}, 만약 B 0% → {pct(cur['big_honey_rate'])}. X1·X2·X3가 차례로 인사합니다."}
s = s.replace("__END__", f"const END={json.dumps(end, ensure_ascii=False)};\n" + open("tools/end.js", encoding="utf-8").read())
s = s.replace("__SCRIPT__", dj(lines))
for k in ("__SCENES__", "__DATA__", "__ALT__", "__CODE__", "__NOTE__", "__FOOT__", "__COMIC__", "__END__", "__EXP__", "__SCRIPT__", "__HARU__"):
    assert k not in s, k
open("index.html", "w", encoding="utf-8").write(s)
print("index.html", len(s.encode()), "bytes")
