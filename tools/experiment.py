"""조수 하루의 3차원 실험실 · EP.10 정답 대신 꿀 한 방울 — 강화학습 재현 코드

초파리가 7 × 7 × 7 격자 공간(X1·X2·X3 = 위치)을 날며 보상만으로 꿀 가는 길을 배운다.
표 방식 Q-러닝(신경망 없음). 순수 NumPy, 시드 고정.

두 가지 '만약' 세계
  만약 A: 꿀 하나뿐인 세계        — Q를 0에서 시작해도 저절로 돌아다님, ε는 학습 중 점수를 깎는 대가
  만약 B: 출발 옆에 작은 꿀(+0.2) — Q를 0에서 시작하면 ε와 상관없이 작은 꿀에 머묾,
                                    기대를 높게(Q 0.5) 시작한 '호기심 초파리'는 큰 꿀을 찾음

    python3 tools/experiment.py        → data/rl_run.json
두 번 실행해 같은 파일이 나오는지 확인한다.
"""
import json
import os

import numpy as np

N = 7                                   # 한 축의 격자점 수 → 343곳
START = (0, 0, 0)
HONEY = (6, 6, 6)                       # 꿀 +1, 도착하면 끝
GAP = (3, 5, 1)                         # 거미줄 벽(x = 3)에 난 구멍 하나
WEBS = {(3, y, z) for y in range(N) for z in range(N)} - {GAP}   # 거미줄 −1, 걸리면 끝
STEP_COST = -0.01
DECOY, DECOY_R = (1, 1, 0), 0.2         # 만약 B의 작은 꿀(두 걸음 옆, 도착하면 끝)
CURIOUS_Q0 = 0.5                        # 호기심 초파리: 모든 Q를 0.5에서 시작
ACTIONS = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
ACT_NAME = ["+x1", "-x1", "+x2", "-x2", "+x3", "-x3"]
MAX_STEPS = 200
ALPHA, GAMMA = 0.5, 0.95
EPISODES = 600
SEEDS = [0, 1, 2, 3, 4]
EPS_MAIN = 0.1
EPS_COMPARE = [0.0, 0.1, 0.5]
SNAP_AT = [0, 10, 25, 50, 100, 200, 400, 600]


def idx(s):
    return (s[0] * N + s[1]) * N + s[2]


def step(s, a, decoy=False):
    d = ACTIONS[a]
    n = tuple(min(N - 1, max(0, s[i] + d[i])) for i in range(3))   # 벽에 부딪히면 제자리
    if n == HONEY:
        return n, 1.0, True
    if decoy and n == DECOY:
        return n, DECOY_R, True
    if n in WEBS:
        return n, -1.0, True
    return n, STEP_COST, False


def greedy(q, rng):
    best = np.flatnonzero(q == q.max())
    return int(rng.choice(best))


def run_episode(Q, eps, rng, learn=True, record=False, decoy=False):
    s, ret, path = START, 0.0, [START]
    for t in range(MAX_STEPS):
        a = int(rng.integers(6)) if rng.random() < eps else greedy(Q[idx(s)], rng)
        n, r, done = step(s, a, decoy)
        if learn:
            target = r if done else r + GAMMA * Q[idx(n)].max()
            Q[idx(s), a] += ALPHA * (target - Q[idx(s), a])
        ret += r
        s = n
        if record:
            path.append(s)
        if done:
            return t + 1, ret, s == HONEY, path
    return MAX_STEPS, ret, False, path


def snapshot(Q):
    V = Q.max(axis=1)
    pol = Q.argmax(axis=1)
    return {"V": [round(float(v), 3) for v in V], "act": [int(a) for a in pol]}


def train(seed, eps, snaps=False):
    rng = np.random.default_rng(seed)
    Q = np.zeros((N ** 3, 6))
    steps, rets, wins, snap = [], [], [], []
    if snaps:
        snap.append({"ep": 0, **snapshot(Q)})
    first_path = None
    for e in range(1, EPISODES + 1):
        n, ret, win, path = run_episode(Q, eps, rng, record=(e == 1))
        if e == 1:
            first_path = path
        steps.append(n); rets.append(round(ret, 3)); wins.append(int(win))
        if snaps and e in SNAP_AT:
            snap.append({"ep": e, **snapshot(Q)})
    return Q, steps, rets, wins, snap, first_path


def evaluate(Q, seed, n=100):
    rng = np.random.default_rng(1000 + seed)
    res = [run_episode(Q, 0.0, rng, learn=False) for _ in range(n)]
    return float(np.mean([r[0] for r in res])), float(np.mean([r[2] for r in res]))


def random_flights(seed, n=200):
    rng = np.random.default_rng(2000 + seed)
    Q0 = np.zeros((N ** 3, 6))
    res = [run_episode(Q0, 1.0, rng, learn=False, record=True) for _ in range(n)]
    return (float(np.mean([r[0] for r in res])), float(np.mean([r[2] for r in res])),
            float(np.mean([r[3][-1] in WEBS for r in res])))


def first_cross(wins, level=0.9, win=20):
    w = np.convolve(wins, np.ones(win) / win, mode="valid")
    hit = np.flatnonzero(w >= level)
    return int(hit[0] + win) if hit.size else None


def world_b(seed, eps, q0):
    """만약 B: 큰 꿀을 처음 찾은 회차, 학습 뒤(ε 0) 큰 꿀에 가는지, 학습 뒤 자취."""
    rng = np.random.default_rng(seed)
    Q = np.full((N ** 3, 6), float(q0))
    found = None
    for e in range(1, EPISODES + 1):
        _, _, _, path = run_episode(Q, eps, rng, record=True, decoy=True)
        if found is None and path[-1] == HONEY:
            found = e
    _, _, _, path = run_episode(Q, 0.0, np.random.default_rng(1000 + seed), learn=False,
                                record=True, decoy=True)
    return found, path[-1] == HONEY, path


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    shortest = sum(abs(a - b) for a, b in zip(START, HONEY))

    # 1) 무작위 비행
    rand = [random_flights(s) for s in SEEDS]
    rand_steps = float(np.mean([r[0] for r in rand]))
    rand_win = float(np.mean([r[1] for r in rand]))
    rand_web = float(np.mean([r[2] for r in rand]))

    # 2) Q-러닝 (ε = 0.1), 시드 다섯 개
    main_runs, eval_steps, eval_win, cross = [], [], [], []
    for s in SEEDS:
        Q, st, rt, wn, sn, fp = train(s, EPS_MAIN, snaps=(s == SEEDS[0]))
        main_runs.append((Q, st, rt, wn, sn, fp))
        es, ew = evaluate(Q, s)
        eval_steps.append(es); eval_win.append(ew)
        cross.append(first_cross(wn))
    Q0, st0, rt0, wn0, snaps, first_path = main_runs[0]
    rng = np.random.default_rng(99)
    _, _, _, learned_path = run_episode(Q0, 0.0, rng, learn=False, record=True)

    # 3) ε 비교: 마지막 100회 평균 누적 보상(학습 중 성적), 시드 평균
    eps_cmp = []
    for eps in EPS_COMPARE:
        last = [float(np.mean(train(s, eps)[2][-100:])) for s in SEEDS]
        eps_cmp.append({"eps": eps, "last100_return": round(float(np.mean(last)), 3)})

    # 4) 만약 B: 출발 두 걸음 옆 작은 꿀
    b_cases = [("eps0", 0.0, 0.0), ("eps0.1", 0.1, 0.0), ("eps0.5", 0.5, 0.0), ("curious", 0.0, CURIOUS_Q0)]
    world_b_out, b_paths = [], {}
    for name, eps, q0 in b_cases:
        res = [world_b(s, eps, q0) for s in SEEDS]
        world_b_out.append({"case": name, "eps": eps, "q0": q0,
                            "big_honey_rate": round(float(np.mean([r[1] for r in res])), 3),
                            "first_found": [r[0] for r in res]})
        b_paths[name] = res[0][2]

    # 5) 그림용: 무작위 비행 자취 5개(시드 0)
    rr = np.random.default_rng(3000)
    rand_paths = [run_episode(np.zeros((N ** 3, 6)), 1.0, rr, learn=False, record=True)[3] for _ in range(5)]

    curve_steps = np.mean([r[1] for r in main_runs], axis=0)
    curve_win = np.mean([r[3] for r in main_runs], axis=0)

    out = {
        "world": {"n": N, "start": START, "honey": HONEY, "gap": GAP,
                  "webs": sorted(WEBS), "step_cost": STEP_COST, "actions": ACT_NAME,
                  "alpha": ALPHA, "gamma": GAMMA, "episodes": EPISODES, "seeds": SEEDS},
        "key": {
            "shortest": shortest,
            "random_steps": round(rand_steps, 1),
            "random_success": round(rand_win, 3),
            "random_web": round(rand_web, 3),
            "learned_steps": round(float(np.mean(eval_steps)), 1),
            "learned_success": round(float(np.mean(eval_win)), 3),
            "first_honey_episode": [int(np.argmax(r[3])) + 1 for r in main_runs],
            "first_90pct_episode": cross,
            "first_90pct_episode_mean": round(float(np.mean([c for c in cross if c])), 1),
            "eps_compare": eps_cmp,
        },
        "world_b": {"decoy": DECOY, "decoy_reward": DECOY_R, "curious_q0": CURIOUS_Q0,
                    "cases": world_b_out, "paths": b_paths},
        "curve": {"steps": [round(float(v), 2) for v in curve_steps],
                  "success": [round(float(v), 3) for v in curve_win]},
        "snapshots": snaps,
        "paths": {"first": first_path, "learned": learned_path, "random": rand_paths},
    }
    os.makedirs(os.path.join(root, "data"), exist_ok=True)
    with open(os.path.join(root, "data", "rl_run.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(json.dumps(out["key"], ensure_ascii=False, indent=1))
    print(json.dumps(out["world_b"]["cases"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
