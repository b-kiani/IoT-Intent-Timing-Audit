"""Hindsight cutoff ceilings on the rotated TAPIR panel (Supplement S34, Fig. 4a).

Place this file beside transfer.py and transfer11.zip from IoT_Provider_Audit_v11.zip
and run  python -B cutoff_ceilings.py  (CPython 3.12 or later, standard library only).
It writes cutoff_ceilings.csv and cutoff_curve.csv to the current directory.

Every description succeeds on one interval of cutoffs (Proposition 5). The script sweeps
those intervals exactly, then replays all menus with transfer.evaluate at each reported
cutoff and stops if the two calculations disagree. Results use test labels.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import transfer as tr

NEVER = -10**12
CAP = 66  # control proposals at the transferred 5% cutoff with BGE titles


def intervals(scores, gold):
    """Return {rule: (low, high)}: success iff low < cutoff <= high; None if never."""
    x = scores[gold]
    a, _, c = sorted((scores[j] for j in range(4) if j != gold), reverse=True)
    if tr.best(scores, range(4), 0)[0] != gold:
        return dict.fromkeys('DRMV')
    raw = {'D': (a, x), 'R': (NEVER, x), 'M': (a - c, x - a), 'V': (NEVER, x - a)}
    return {k: v if v[1] > v[0] else None for k, v in raw.items()}


def control(scores, gold, gap):
    a, b, _ = sorted((scores[j] for j in range(4) if j != gold), reverse=True)
    return a - b if gap else a


def sweep(spans, controls):
    spans = [s for s in spans if s]
    points = []
    for t in sorted({h for _, h in spans} | {l + 1 for l, _ in spans if l > NEVER}):
        points.append((sum(l < t <= h for l, h in spans), -sum(c >= t for c in controls), t))
    return points


def main():
    rows, models, _ = tr.inp()
    test = [i for i, r in rows.items() if r['split'] == 'test' and r['gold'] != '-1']
    gold = {i: int(rows[i]['gold']) for i in test}
    services = sorted({rows[i]['service'] for i in test})
    assert len(test) == 1107 and len(services) == 16
    out, curve = [], []
    for name in sorted(models):
        sc = models[name]
        span = {i: intervals(sc[i], gold[i]) for i in test}
        ctrl = {g: [control(sc[i], gold[i], g) for i in test] for g in (0, 1)}

        def replay(rule, t):
            gap, veto = int(rule in 'MV'), int(rule in 'RV')
            total = tr.fold(tr.evaluate(gold[i], tr.generate(gold[i], sc[i], gap), t, veto) for i in test)
            return total[1], total[6]

        pts = {r: sweep([span[i][r] for i in test], ctrl[r in 'MV']) for r in 'DRMV'}
        s, n, t = max(pts['D'])
        assert replay('D', t) == (s, -n)
        r_same, n_same = replay('R', t)
        assert n_same == -n
        per_service = 0
        for p in services:
            per_service += max((q[0] for q in sweep([span[i]['D'] for i in test if rows[i]['service'] == p], [])), default=0)
        capped = {}
        for r in 'DRMV':
            k, m, u = max(q for q in pts[r] if -q[1] <= CAP)
            assert replay(r, u) == (k, -m)
            capped[r] = k
        full = sum(tr.best(sc[i], range(4), 0)[0] == gold[i] for i in test)
        out.append([name, full, s, -n, r_same, per_service, *(capped[r] for r in 'DRMV')])
        print(out[-1])
        if name == 'bge':
            curve = [(r, -b, a) for r in 'DRMV' for a, b, _ in pts[r]]
    with open('cutoff_ceilings.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow('scorer full_correct D_ceiling controls_at_D_ceiling R_same_cutoff D_per_service_ceiling D_cap66 R_cap66 M_cap66 V_cap66'.split())
        w.writerows(out)
    with open('cutoff_curve.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['rule', 'control_proposals', 'strict'])
        w.writerows(sorted(set(curve)))
    print('Verified', len(out), 'scorers against exhaustive menus.')


if __name__ == '__main__':
    main()
