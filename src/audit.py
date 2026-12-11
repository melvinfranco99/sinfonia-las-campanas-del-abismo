"""Auditoría: notas largas fuera de la armonía y notas fuera de registro."""
import bisect
from engine import DIV
from collections import Counter, defaultdict


def audit(S, verbose=20):
    tl = sorted(S.tl, key=lambda t: t[0])
    starts = [t[0] for t in tl]

    def chord_at(pos):
        i = bisect.bisect_right(starts, pos) - 1
        if i < 0: return None
        s, e, c, n = tl[i]
        return c if pos < e else None

    mnum = lambda pos: S.measures.index(S.measure_at(pos)) + 1
    bad = defaultdict(list)
    rng = []
    for pid in S.order:
        P = S.parts[pid]
        if P.unp: continue
        for e in P.events:
            for p in e.pitches:
                if p[1] < P.lo or p[1] > P.hi:
                    rng.append((pid, mnum(e.start), p[1]))
            if e.dur < DIV:
                continue
            # tiempo total sonando fuera del acorde (muestreo por corchea)
            for p in e.pitches:
                off = 0; first = None; strong = False
                t = e.start
                while t < e.end:
                    c = chord_at(t)
                    if c is not None and p[1] % 12 not in c.pcmap:
                        off += DIV // 2
                        if first is None: first = (t, c.name)
                        mm = S.measure_at(t)
                        if t == mm.start: strong = True
                    t += DIV // 2
                if off >= 2 * DIV or (off >= DIV and strong):
                    bad[(mnum(first[0]), first[1])].append((pid, p[1] % 12))
    print(f'notas fuera de registro: {len(rng)}')
    for r in rng[:verbose]: print('  ', r)
    print(f'compases con choques (nota larga fuera del acorde): {len(bad)}')
    items = sorted(bad.items())
    for (m, cn), L in items[:verbose * 3]:
        cnt = Counter(L)
        print(f'  c.{m:4d} [{cn}] ' + ', '.join(f'{pid}:{pc}x{k}' for (pid, pc), k in cnt.items()))
    return rng, bad
