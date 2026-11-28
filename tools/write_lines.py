"""대사 원본 → data/haru_lines.json · data/haru_exp.json · data/comic.json
화자는 표정 키로 정한다: 접두어 없음 = 조수 하루, fly_ = 초파리 연구원, jup_ = 주판봇, doc_ = 박사.
숫자는 모두 data/rl_run.json(시드 0~4)에서 온 값이다. 아래 check()가 길이·숫자 개수·금지 표현을 점검한다."""
import json, re

R = json.load(open("data/rl_run.json", encoding="utf-8"))
K, WB, SN = R["key"], R["world_b"], R["snapshots"]
f3 = lambda v: f"{v:.3f}"
mean = lambda a: sum(a) / len(a)
cur = next(c for c in WB["cases"] if c["case"] == "curious")
found = mean(cur["first_found"])
first_honey = round(mean(K["first_honey_episode"]))
c90 = round(K["first_90pct_episode_mean"])
eps = {e["eps"]: e["last100_return"] for e in K["eps_compare"]}
idx = lambda x, y, z: (x * 7 + y) * 7 + z
v_start = SN[-1]["V"][idx(0, 0, 0)]
v_gap = SN[-1]["V"][idx(3, 5, 1)]
nz = lambda s: sum(1 for v in s["V"] if v != 0)
learned_n = len(R["paths"]["learned"]) - 1

COMIC = {
    "t": "만화로 보는 상황", "code": [],
    "img": ["c1_hide", "c2_lost", "c3_abacus", "c4_grid"],
    "faces": [["f_doc", "f_haru"], ["f_fly"], ["f_jup", "f_haru", "f_fly"], ["f_haru", "f_x1", "f_x2", "f_x3"]],
    "exp": ["doc_wink", "fly_sweat", "jup_proud", "sparkle"],
    "lines": [
        "쉿, 오늘 과제예요. 이 상자 어딘가에 꿀 한 방울을 숨겨 뒀어요.",
        "어디로 가야 해요? 아무도 길을 안 알려 줘요. 앗, 거미줄!",
        "딸깍! 지도는 없어도 주판은 있어요. 날 때마다 알을 고쳐 둘게요.",
        "정답 대신 꿀 한 방울… 좌표 방에서 길을 배우게 해 봐요!",
    ],
    "alt": "만화 4장: 박사가 빛나는 점 격자 상자 한쪽 모서리에 꿀 한 방울을 몰래 숨기고, 길을 모르는 초파리가 헤매다 거미줄에 걸리고, 주판봇이 아직 아무것도 세지 않은 넓은 주판을 꺼내고, 하루 뒤로 좌표 격자와 세 축이 자라납니다.",
}

PARTS = [
    ("인트로: 정답 대신 꿀", [], [
        ("happy", "안녕하세요, 조수 하루예요. 오늘은 정답도, 가격표도 없어요. 꿀만 있어요."),
        ("fly_sweat", "처음 날았을 땐 몇 걸음 만에 거미줄에 걸렸어요. 회색 선이 제 자취예요."),
        ("cheer", f"학습한 뒤엔 구멍을 지나 {learned_n}걸음 만에 꿀에 닿아요. 가장 짧은 길이에요."),
        ("jup_proud", "딸깍! 아무도 정답을 안 알려 줬어요. 받은 점수만 주판에 적었어요."),
    ]),
    ("상태 공간과 보상", [1, 2, 4], [
        ("point", "x1, x2, x3 세 축이 초파리의 위치예요. x2는 높이라 위아래로도 날아요."),
        ("neutral", "한 번에 한 축으로 한 걸음, 행동은 여섯 가지예요."),
        ("think", "꿀은 점수를 주고 거미줄은 깎아요. 한 걸음마다 −0.01이라 빨리 갈수록 이득이에요."),
        ("jup_point", "자리 343곳마다 여섯 방향, 숫자 2,058개가 제 주판이에요. 이게 Q표예요."),
    ]),
    ("에피소드와 누적 보상", [4], [
        ("fly_sweat", "제멋대로 다섯 번 날아 봤어요. 다섯 번 다 거미줄에 걸렸어요."),
        ("neutral", f"200번 날면 평균 {K['random_steps']}걸음 만에 끝나요. 출발부터 끝까지 한 번이 에피소드예요."),
        ("point", "먼 꿀은 조금 깎아서 봐요. 한 걸음 멀어질 때마다 0.95를 곱해요."),
        ("think", f"가장 먼 꿀도 {0.95 ** 17:.3f}쯤으로 보여요. 곱하는 수가 0.5면 거의 사라져요."),
    ]),
    ("가치 V: 색 구름", [5, 7], [
        ("think", "처음엔 어느 자리가 좋은지 몰라요. 모든 자리 값이 0이에요."),
        ("point", "내 자리 값은 받은 보상에, 다음 자리 값의 0.95배를 더한 거예요."),
        ("cheer", "600번 날고 나니 꿀 쪽 자리부터 금색으로 물들었어요."),
        ("jup_point", f"출발 자리는 {f3(v_start)}, 거미줄 구멍 자리는 {f3(v_gap)}이에요. 꿀에 가까울수록 커요."),
    ]),
    ("Q-러닝: 화살표 밭", [3, 5, 6, 8], [
        ("jup_proud", "날 때마다 한 줄씩 알을 고쳐요. 옛 값을 목표 쪽으로 절반 옮겨요."),
        ("jup_neutral", f"10번 날고 나서 고친 자리는 {nz(SN[1])}곳뿐이에요. 화살표가 드문드문해요."),
        ("fly_surprise", f"꿀을 처음 맛본 건 평균 {first_honey}번째 비행이에요. 그때부터 금색이 번져요."),
        ("point", f"600번 뒤엔 {nz(SN[-1])}곳에 화살표가 생겼어요. 거의 다 구멍 쪽을 가리켜요."),
        ("cheer", "화살표만 따라가면 그게 학습한 길이에요."),
    ]),
    ("탐험: 두 가지 만약", [3, 9], [
        ("fly_think", "제멋대로 나는 비율 ε를 키우면 더 잘 배울까요? 만약 A부터 봐요."),
        ("surprise", f"꿀이 하나뿐이면 ε 0이 {f3(eps[0.0])}으로 가장 좋았어요. 안 가 본 길이 더 좋아 보여서 저절로 돌아다녀요."),
        ("jup_sweat", "만약 B예요. 출발 두 걸음 옆에 작은 꿀을 하나 더 놨어요."),
        ("fly_sweat", "작은 꿀만 맛보고 그대로 머물렀어요. ε를 0.5까지 키워도 큰 꿀은 못 찾았어요."),
        ("fly_sparkle", f"모르는 곳에 기대를 걸고 0.5에서 시작했더니, 평균 {found:.0f}번째에 큰 꿀을 찾았어요!"),
        ("cheer", "탐험은 제멋대로 날기만이 아니라, 모르는 곳에 기대를 거는 일이기도 해요."),
    ]),
    ("잘 배웠나?", [10], [
        ("fly_think", "정답이 없는데 잘 배웠는지 어떻게 알아요?"),
        ("point", "걸음 수를 보면 돼요. 회차가 갈수록 줄어 최단 18걸음에 붙어요."),
        ("cheer", f"꿀 도착 비율도 봐요. 평균 {c90}번째 비행에서 90%를 넘었어요."),
    ]),
    ("연표", [], [
        ("jup_point", "자리 값을 다음 자리 값으로 쓰는 식은 1957년 벨만에게서 왔어요."),
        ("fly_point", "1989년 왓킨스가 Q-러닝을 냈고, 1992년 다얀과 함께 맞는 값에 닿음을 보였어요."),
        ("point", "기대를 높게 시작하는 요령도 서튼·바르토 교과서에 나와요."),
    ]),
    ("코드와 결과", [], [
        ("point", "핵심은 두 줄이에요. 행동 고르기 한 줄, 주판알 고치기 한 줄이에요."),
        ("jup_point", "만약 A의 ε 비교와 만약 B의 두 초파리도 한 표에 모았어요."),
        ("think", "줄마다 해당 코드가 켜져요. 숫자는 시드 다섯 개의 평균이에요."),
    ]),
    ("정리와 대가", [10], [
        ("fly_sweat", "처음 비행은 거미줄에서 끝났어요."),
        ("cheer", f"학습 뒤엔 {learned_n}걸음, 가장 짧은 길로 꿀에 닿았어요."),
        ("point", "정답 대신 보상만 있어도 길을 배울 수 있었어요. 이게 강화학습이에요."),
        ("think", f"대가도 있어요. 꿀을 처음 맛보기까지 평균 {first_honey}번을 헤맸고, 작은 꿀 하나가 길을 바꿨어요."),
        ("wink", "다음 실험에서 또 만나요. X1, X2, X3도 고마워요!"),
    ]),
]

BANNED = ["사다리", "관통", "칸", "완벽", "무조건", "수포자", "통포자"]   # 지침서 5.3 금지 표현
def check():
    n, bad, who = 0, [], {"haru": 0, "fly": 0, "jup": 0, "doc": 0}
    allines = [(e, s) for _, _, ls in PARTS for e, s in ls] + list(zip(COMIC["exp"], COMIC["lines"]))
    for ex, s in allines:
        n += 1; who[ex.split("_")[0] if "_" in ex else "haru"] += 1
        t = re.sub(r"[xX][123]", "", s)
        nums = re.findall(r"\d[\d,]*\.?\d*", t)
        if len(s) > 66: bad.append(("길이", len(s), s))
        if len(nums) > 2: bad.append(("숫자", nums, s))
        for w in BANNED:
            if w in s: bad.append(("금지", w, s))
    return n, bad, who

n, bad, who = check()
print("대사", n, "개(만화 포함) · 화자", who, "· 점검", bad or "통과")
json.dump([{"t": t, "code": c, "lines": [[s, s] for _, s in ls]} for t, c, ls in PARTS],
          open("data/haru_lines.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump([[e for e, _ in ls] for _, _, ls in PARTS], open("data/haru_exp.json", "w"))
json.dump(COMIC, open("data/comic.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
