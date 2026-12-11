"""Utilidades de orquestación compartidas por los cuatro movimientos."""
from engine import DIV, dsh, Key


class Ctx:
    S = None


def rit(sec, b0, b1, a, z, text='rit.', steps_per_bar=None):
    S = sec.S
    if text:
        sec.gtext(b0, text, weight=None, style='italic')
    pos = sec.bars[b0]
    end = sec.bars[b1] if b1 < len(sec.bars) else sec.end
    n = (end - pos) // DIV
    for i in range(n):
        if i == 0 and pos == sec.start:
            continue
        S.silent_tempo(pos + i * DIV, a + (z - a) * i / max(1, n - 1))


def title(sec, text, sub=None):
    sec.S.reh = 0
    sec.gtext(0, text, weight='bold', size=18)
    if sub:
        sec.gtext(0, sub, weight=None, style='italic', size=11)


# ---------------------------------------------------------------- patrones por compás
def pat(sec, kind):
    n, d = sec.ts
    if d == 4:
        q = n
        return {
            'pulse8': ' '.join(['e'] * (2 * q)),
            'pulse8s': ' '.join(['e*'] * (2 * q)),
            'pulse16': ' '.join(['s'] * (4 * q)),
            'trip': ' '.join(['t'] * (3 * q)),
            'q': ' '.join(['q'] * q),
            'qs': ' '.join(['q*'] * q),
            'h': ' '.join(['h'] * (q // 2)) if q % 2 == 0 else 'h. ' if q == 3 else 'h',
            'w': {4: 'w', 3: 'h.', 2: 'h', 6: 'w h'}[q],
            'off': ' '.join(['-e e*'] * q),
            'march_b': 'q> -q q -q' if q == 4 else 'q -q -q',
            'march_c': '-e e* -e e* -e e* -e e*' if q == 4 else '-q q* q*',
            'waltz_b': 'q -q -q',
            'waltz_c': '-q q* q*',
            'stab1': 'q^ -q -h' if q == 4 else 'q^ -q -q',
            'stab13': 'q^ -q q^ -q' if q == 4 else 'q^ -q -q',
            'motto': 'h> q. e' if q == 4 else 'h> q',
        }[kind]
    raise ValueError(sec.ts)


def str_acc(sec, d, kind='sus', b=None, hp=None, cb=True, vn1=False, vc=True, mute=False):
    """Acompañamiento de cuerdas equilibrado (vn2, va, vc, cb)."""
    upper = (['vn1'] if vn1 else []) + ['vn2', 'va']
    rngs = {'vn1': (67, 86), 'vn2': (60, 79), 'va': (53, 69)}
    if kind == 'sus':
        for p in upper:
            sec.chords(p, n=2, rng=rngs[p], b=b, dyn=d, hp=hp)
    elif kind == 'trem':
        for p in upper:
            sec.chords(p, n=2, rng=rngs[p], b=b, dyn=d, hp=hp, trem=3)
    elif kind in ('pulse8', 'pulse16', 'trip', 'off', 'march_c', 'waltz_c', 'q', 'qs', 'pulse8s'):
        for p in upper:
            sec.chords(p, n=2, rng=rngs[p], rhythm=pat(sec, kind), b=b, dyn=d, hp=hp)
    if vc:
        bk = {'sus': 'sus', 'trem': 'sus', 'pulse8': 'q', 'pulse16': 'q', 'trip': 'q', 'off': 'march_b',
              'march_c': 'march_b', 'waltz_c': 'waltz_b', 'q': 'q', 'qs': 'qs', 'pulse8s': 'q'}[kind]
        r = 'sus' if bk == 'sus' else pat(sec, bk)
        sec.bass('vc', rhythm=r, b=b, dyn=d, hp=hp, trem=3 if kind == 'trem' else 0,
                 tone='alt' if kind == 'waltz_c' else 'bass')
        if cb:
            sec.bass('cb', rhythm=r, b=b, dyn=d, hp=hp, tone='alt' if kind == 'waltz_c' else 'bass')


def winds_pad(sec, d, parts=('fl', 'ob', 'cl', 'bsn'), b=None, hp=None, rhythm='sus', n=2, arts=''):
    for p in parts:
        if p in ('bsn',):
            sec.chords(p, n=n, rng=(45, 62), b=b, dyn=d, hp=hp, rhythm=rhythm, arts=arts)
        else:
            sec.chords(p, n=n, b=b, dyn=d, hp=hp, rhythm=rhythm, arts=arts)


def horns_pad(sec, d, parts=('hn1', 'hn3'), b=None, hp=None, rhythm='sus', arts='', expr=None):
    for p in parts:
        sec.chords(p, n=2, b=b, dyn=d, hp=hp, rhythm=rhythm, arts=arts, expr=expr)


def brass_tutti(sec, d, rhythm='sus', b=None, hp=None, arts='', horns=('hn1', 'hn3', 'hn5', 'hn7'),
                tpts=('tpt1', 'tpt3'), low=True, expr=None, ferm=False):
    for p in horns:
        sec.chords(p, n=2, b=b, dyn=d, hp=hp, rhythm=rhythm, arts=arts, expr=expr, ferm_last=ferm)
    for p in tpts:
        sec.chords(p, n=2, b=b, dyn=d, hp=hp, rhythm=rhythm, arts=arts, ferm_last=ferm)
    if low:
        sec.chords('tbn', n=2, rng=(50, 67), b=b, dyn=d, hp=hp, rhythm=rhythm, arts=arts, ferm_last=ferm)
        sec.bass('btbn', rhythm=rhythm, b=b, dyn=d, hp=hp, arts=arts, ferm_last=ferm, rng=(33, 50))
        sec.bass('tba', rhythm=rhythm, b=b, dyn=d, hp=hp, arts=arts, ferm_last=ferm)


def low_bass(sec, d, parts=('bsn', 'cbsn'), b=None, hp=None, rhythm='sus', arts=''):
    for p in parts:
        sec.bass(p, rhythm=rhythm, b=b, dyn=d, hp=hp, arts=arts)


def crash(sec, bar, beat=0, d='ff', bd=True, tt=False, dur='h'):
    sec.hit('cym', bar, beat, dur, '>', d)
    if bd:
        sec.hit('bd', bar, beat, 'q', '>', d)
    if tt:
        sec.hit('tt', bar, beat, 'w', '>', d)


def roll(sec, pid, b, d, hp=None):
    sec.perc(pid, _rollpat(sec), b=b, dyn=d, hp=hp)


def _rollpat(sec):
    n, d = sec.ts
    return {(4, 4): 'w%', (3, 4): 'h.%', (2, 4): 'h%', (3, 2): 'w.%', (6, 4): 'w.%'}.get((n, d), 'w%')


def timp_roll(sec, b, d, hp=None, tone='root'):
    sec.timp(_rollpat(sec), b=b, dyn=d, hp=hp, tone=tone)


def mel_tutti_hi(sec, m, oct, d, b=0, hp=None, extra=(), expr=None):
    """Melodía en registro agudo: Vl.I (8ª), Fl., Ob., Vl.II."""
    sec.mel([('vn1', 1), ('vn2', 0), ('fl', 1), ('ob', 0)] + list(extra), m, oct=oct, dyn=d, b=b, hp=hp, expr=expr)
