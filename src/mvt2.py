"""II. Valse fantastique — Ländler (Trío) (sib mayor)."""
from engine import Key, DIV
from common import *

W = ("rq 5,q 3q | 3h 2q | 2h. | 2q 1q 7,q | 7,q 2q 4q | 4h 3q | 3h. | 3q rq 5,q | "
     "5h 1'q | 1'h 6q | 5h 3q | 2h. | 6q 7q 1'q | 2'h 1'q | 7h 4q | 1'h rq")
W_CH = "I | I | V7 | V7 | V7 | V7 | I | I | I | IV | I:5 | V7 | vi | ii | V7 | I"
WB = ("1h 3q | 5h. | 6h 5q | #7,h. | 2h 4q | 6h 5q | 3h 2q | 1h rq | "
      "3h 6q | 4h. | b2h 4q | #7,h. | 1h 3q | 4h 6q | 5h #7,q | 1h.")
WB_CH = "i | i | iv | V7 | V7 | Vb9 | i | i | VI | iv | N | V7 | i | iv | V7 | i"
W3 = ("5h 6q | 5h 3q | 4h 2q | 7,h. | 2h 4q | 5h 4q | 3h 2q | 1h. | "
      "1'h 6q | 4h 6q | 5h 3q | 3h 1q | 2h 4q | 5h 2'q | 7h 4q | 1'h.")
W3_CH = "I | I | V7 | V7 | V7 | V7 | I | I | IV | IV | I | vi | ii7 | V7 | V7 | I"
L1 = "1e 2e 3q 5q | 5q 6e 5e 3q | 2q 4e 2e 7,q | 1q 5,q 1q | 3e 4e 5q 1'q | 6q 1'e 6e 4q | 2q 5q 4q | 3q 1q rq"
L1_CH = "I | I | V7 | I | I | IV | V7 | I"
L2 = "2q. 3e 4q | 5h 4q | 3q 5q 1'q | 3'h. | 2'q 1'q 6q | 5q 2q 7,q | 4q 2q 7,q | 1h rq"
L2_CH = "V7 | V7 | I | I | ii | V7 | V7 | I"
PAST = "5h. | 3'h 2'q | 1'h. | 5h. | 6h 1'q | 5h 3q | 2h. | 2h. | 5h. | 3'h 2'q | 1'h 5q | 6h 4q | 3h 2q | 2h 5,q | 1h. | 1h."
PAST_CH = "I | I | I | I | IV | I | V | V | I | I | I | IV | I:5 | V7 | I | I"


def waltz_acc(sec, d, b=None, hp=None, horns=True, pizz=False, harp=True):
    sec.bass(['vc', 'cb'], rhythm='q -q -q', b=b, dyn=d, hp=hp, tone='altbar')
    sec.chords('vn2', n=2, rng=(62, 77), rhythm='-q q* q*', b=b, dyn=dsh(d, -1), hp=hp)
    sec.chords('va', n=2, rng=(55, 69), rhythm='-q q* q*', b=b, dyn=dsh(d, -1), hp=hp)
    if horns:
        sec.chords('hn3', n=2, rhythm='-q q* q*', b=b, dyn=dsh(d, -1), hp=hp)
    if harp:
        sec.bass('hp', rhythm='q -q -q', b=b, dyn=d, tone='altbar')


def build(S):
    S.set_key('Bb', 'major'); S.meter(3, 4)
    S.tempo(150, 'Allegro moderato. Tempo di valse', unit='half', dot=True, shown=50)
    # ---------------------------------------------------------------- introducción
    s = S.section(8, "I | I | I | I | V7 | V7 | V7 | V7")
    title(s, 'II. Valse fantastique')
    S.measures[S.measures.index(S.measure_at(s.start))].page_break = True
    s.text(['vc', 'cb', 'vn2', 'va'], 0, 'pizz.')
    s.bass(['vc', 'cb'], rhythm='q -q -q', dyn='p', tone='altbar')
    s.chords(['vn2', 'va'], n=2, rng=(57, 74), rhythm='-q q* q*', dyn='pp')
    s.arp(['hp'], (46, 82), unit='e', dyn='mp', b=(0, 8), shape='wave')
    s.mel([('cl', 0)], "rh. | rh. | rq 5,q 1q | 3q 5q 1'q | 7h. | 2'h 1'q | 7q 5q 4q | 2q 7,q 5,q", oct=4,
          dyn='p', expr='dolce, grazioso', hp=[('<', 2, 4, 'mf'), ('>', 6, 8, 'p')])
    s.perc('tri', 'q -q -q', b=(4, 8), dyn='pp')

    # ---------------------------------------------------------------- vals A
    a = S.section(16, W_CH)
    a.gtext(0, 'A', weight='bold')
    a.text(['vn2', 'va'], 0, 'arco')
    a.mel([('vn1', 0)], W, oct=4, dyn='p', expr='dolce cantabile',
          hp=[('<', 8, 10, 'mf'), ('>', 12, 16, 'p')])
    waltz_acc(a, 'p', horns=True)
    a.counter('bsn', (46, 60), rhythm='h.', dyn='pp', b=(8, 16))
    a.chords('fl', n=2, rhythm='h.', b=(12, 16), dyn='pp')

    a = S.section(16, W_CH)
    a.mel([('vn1', 1), ('fl', 1), ('ob', 0)], W, oct=4, dyn='mf', expr='brillante',
          hp=[('<', 8, 11, 'f'), ('>', 13, 16, 'mf')])
    a.mel([('vn2', 0), ('cl', 0)], W, oct=4, dyn='mf')
    a.mel([('glock', 0)], "rq 5,q 3q | 3h rq | rh. | rh. | rh. | rh. | rh. | rh. | 5h 1'q | 1'h rq", oct=6, dyn='mp')
    a.text(['vc', 'cb'], 0, 'arco')
    a.bass(['vc', 'cb'], rhythm='q -q -q', dyn='mf', tone='altbar')
    a.chords('va', n=2, rng=(55, 69), rhythm='-q q* q*', dyn='mp')
    a.chords(['hn1', 'hn3'], n=2, rhythm='-q q* q*', dyn='mp')
    a.bass('bsn', rhythm='q -q -q', dyn='mp', tone='altbar')
    a.arp(['hp'], (58, 89), unit='e', dyn='mf', shape='up', b=(0, 8))
    a.perc('tri', 'q -q -q', b=(8, 12), dyn='p')
    a.counter('cel', (72, 88), rhythm='q q q', b=(12, 16), dyn='mp')

    # ---------------------------------------------------------------- vals B (sol menor)
    b = S.section(16, WB_CH, key=Key('G', 'minor'))
    b.gtext(0, 'B', weight='bold')
    b.mel([('ob', 0)], WB, oct=4, dyn='mf', expr='malinconico', hp=[('<', 8, 11, 'f'), ('>', 12, 16, 'mp')])
    b.mel([('cl', 0)], WB, oct=4, dyn='mp')
    waltz_acc(b, 'p', horns=False, harp=False)
    b.chords('bsn', n=2, rng=(45, 60), rhythm='h.', dyn='pp')
    b.chords('hn1', n=2, rhythm='h.', b=(8, 16), dyn='pp', hp=[('<', 8, 11, 'p'), ('>', 12, 16, 'pp')])

    b = S.section(16, WB_CH)
    b.mel([('vn1', 0), ('vc', -1)], WB, oct=5, dyn='f', expr='appassionato', hp=[('<', 8, 11, 'ff'), ('>', 13, 16, 'mf')])
    b.mel([('fl', 0), ('cl', 0)], WB, oct=5, dyn='mf', b=0)
    b.bass('cb', rhythm='q -q -q', dyn='f', tone='altbar')
    b.chords(['vn2', 'va'], n=2, rhythm='-q q q', dyn='mf')
    b.chords(['hn1', 'hn3'], n=2, rhythm='-q q> q', dyn='mf', b=(8, 16))
    b.chords('tbn', n=2, rhythm='h.', b=(8, 12), dyn='p', hp=('<', 'mf'))
    b.bass('tba', rhythm='q -q -q', b=(8, 12), dyn='mp')
    b.timp('q -q -q', b=(8, 12), dyn='mp')
    b.hit('cym', 10, 0, 'h', '>', 'f')
    b.arp(['hp'], (50, 86), unit='e', b=(8, 16), dyn='f')

    # ---------------------------------------------------------------- vals A tutti
    a = S.section(16, W_CH, key=Key('Bb', 'major'))
    a.gtext(0, 'A', weight='bold')
    a.mel([('vn1', 1, 'dbl'), ('fl', 1), ('picc', 1), ('ob', 1), ('cl', 0), ('tpt1', 0)], W, oct=4, dyn='f',
          hp=[('<', 8, 11, 'ff'), ('>', 14, 16, 'f')])
    a.mel([('vn2', 0), ('va', 0), ('hn5', 0)], W, oct=4, dyn='f')
    a.bass(['vc', 'cb', 'bsn', 'tba'], rhythm='q -q -q', dyn='f', tone='altbar')
    a.chords(['hn1', 'hn3', 'hn7'], n=2, rhythm='-q q^ q^', dyn='mf')
    a.chords('tbn', n=2, rhythm='-q q* q*', dyn='mf')
    a.timp('q -q -q', dyn='mf')
    a.perc('tri', 'q -q -q', dyn='mf')
    for k in (0, 4, 8, 12):
        a.hit('cym', k, 0, 'h', '>', 'f')
    a.arp(['hp'], (58, 91), unit='e', dyn='f', b=(0, 16))

    # ---------------------------------------------------------------- vals C (mib mayor)
    c = S.section(16, W3_CH, key=Key('Eb', 'major'))
    c.gtext(0, 'C', weight='bold')
    c.mel([('fl', 0), ('cel', 1)], W3, oct=5, dyn='p', expr='leggiero, grazioso', hp=[('<', 8, 10, 'mp'), ('>', 12, 16, 'p')])
    c.text(['vc', 'cb', 'vn2', 'va'], 0, 'pizz.')
    c.bass(['vc', 'cb'], rhythm='q -q -q', dyn='p', tone='altbar')
    c.chords(['vn2', 'va'], n=2, rng=(57, 74), rhythm='-q q* q*', dyn='pp')
    c.arp(['hp'], (51, 84), unit='e', dyn='p', shape='wave')
    c.counter('cl', (58, 72), rhythm='h.', dyn='pp')
    c = S.section(16, W3_CH)
    c.mel([('vn1', 0), ('ob', 0)], W3, oct=5, dyn='mf', expr='espressivo', hp=[('<', 8, 11, 'f'), ('>', 13, 16, 'mp')])
    c.counter(['vc'], (48, 62), rhythm='q q q', dyn='mf', arts='')
    c.text(['vc', 'vn2', 'va'], 0, 'arco')
    c.bass('cb', rhythm='q -q -q', dyn='mf', tone='altbar')
    c.chords(['vn2', 'va'], n=2, rhythm='-q q* q*', dyn='mp')
    c.chords(['hn1', 'hn3'], n=2, rhythm='h.', dyn='p')
    c.perc('tri', '-q q -q', b=(8, 12), dyn='p')
    c.mel([('glock', 0)], "1'h. | 2'h. | 5'h. | 1''h.", oct=5, b=12, dyn='mp')

    # ---------------------------------------------------------------- Valse triste (re menor)
    WM = ("rq 5,q 3q | 3h 2q | 2h. | 2q 1q #7,q | #7,q 2q 4q | 4h 3q | 3h. | 3q rq 5,q | "
          "5h 1'q | 1'h 6q | 5h 3q | 2h. | 6q 7q 1'q | 2'h 1'q | #7h 4q | 1'h rq")
    WM_CH = "i | i | V7 | V7 | V7 | V7 | i | i | i | iv | i:5 | V7 | VI | iio | V7 | i"
    S.tempo(120, 'Valse triste. Poco meno mosso', unit='half', dot=True, shown=40)
    v = S.section(16, WM_CH, key=Key('D', 'minor'))
    v.gtext(0, 'Valse triste', weight='bold')
    v.mel([('vc', 0)], WM, oct=3, dyn='mp', expr='Solo, molto espressivo',
          hp=[('<', 8, 10, 'mf'), ('>', 12, 16, 'p')])
    v.text(['vn1', 'vn2', 'va'], 0, 'con sord.')
    v.chords(['vn2', 'va'], n=2, rng=(57, 72), rhythm='-q q q', dyn='pp')
    v.text('cb', 0, 'pizz.')
    v.bass('cb', rhythm='q -q -q', dyn='pp', tone='altbar')
    v.bass('hp', rhythm='q -q -q', dyn='p', tone='altbar')
    v.counter('vn1', (69, 81), rhythm='h.', dyn='ppp', b=(8, 16))
    v.counter('ob', (67, 79), rhythm='h.', dyn='pp', b=(12, 16))
    rit(v, 14, 16, 120, 108)
    S.tempo(150, 'Tempo I', unit='half', dot=True, shown=50)

    # ---------------------------------------------------------------- vals A (abreviado) y transición
    a = S.section(16, W_CH, key=Key('Bb', 'major'))
    a.text(['vn1', 'vn2', 'va'], 0, 'senza sord.')
    a.mel([('vn1', 0), ('fl', 0)], W, oct=5, dyn='mf', hp=[('<', 8, 11, 'f'), ('>', 12, 16, 'p')])
    a.mel([('vc', 0)], W, oct=3, dyn='mf')
    a.text('cb', 0, 'arco')
    waltz_acc(a, 'mp', horns=True, harp=True)
    a.bass('cb', rhythm='q -q -q', dyn='mp', tone='altbar')
    t = S.section(8, "V7/IV | V7/IV | IV | IV | V7 | V7 | V7 | V7")
    t.mel([('ob', 0)], "5h. | b7h 5q | 4h. | 6h 4q | 2h. | 7,h 2q | 4h. | 4h.@", oct=4, dyn='p', expr='poco a poco ritardando')
    t.chords(['vn2', 'va'], n=2, dyn='pp', hp=('>', 'ppp'))
    t.bass(['vc', 'cb'], rhythm='h.', dyn='pp')
    t.chords('hn1', n=2, b=(4, 8), dyn='pp', ferm_last=True)
    rit(t, 2, 8, 150, 110)

    # ================================================================= TRÍO — LÄNDLER
    S.tempo(120, 'Trio. Gemächlich — Ländler, etwas täppisch und sehr derb')
    l = S.section(8, L1_CH, key=Key('Eb', 'major'))
    l.gtext(0, 'Trío', weight='bold')
    l.mel([('bsn', 0), ('va', 0)], L1, oct=3, dyn='f', expr='derb, schwer', arts='')
    l.bass(['cb', 'vc'], rhythm='q -q -q', dyn='f', tone='altbar')
    l.chords('hn3', n=2, rhythm='-q q> q>', dyn='mf')
    l.chords('vn2', n=2, rng=(60, 74), rhythm='-q q> q>', dyn='mf')
    l = S.section(8, L1_CH)
    l.mel([('ebcl', 0), ('ob', 0)], L1, oct=5, dyn='f', expr='keck, schreiend')
    l.mel([('hn1', 0)], L1, oct=4, dyn='mf')
    l.bass(['cb', 'vc', 'bsn'], rhythm='q -q -q', dyn='f', tone='altbar')
    l.chords(['vn2', 'va'], n=2, rhythm='-q q> q>', dyn='mf')
    l.perc('bd', 'q -q -q', dyn='mp')
    l = S.section(8, L2_CH)
    l.mel([('vn1', 0), ('vn2', -1)], L2, oct=5, dyn='ff', expr='mit Schwung')
    l.mel([('vc', 0), ('hn5', 0)], L2, oct=3, dyn='f')
    l.bass(['cb', 'bsn', 'tba'], rhythm='q -q -q', dyn='f', tone='altbar')
    l.chords(['va', 'hn3'], n=2, rhythm='-q q> q>', dyn='f')
    l.chords('tbn', n=2, rhythm='-q q* q*', dyn='mf')
    l.perc('bd', 'q -q -q', dyn='f'); l.perc('cym', 'q -q -q', b=(0, 1), dyn='f')
    l.perc('tamb', '-q q q', dyn='mf')
    l = S.section(8, L1_CH)
    l.mel([('vn1', 1), ('fl', 1), ('picc', 0), ('ebcl', 0), ('cl', 0), ('tpt1', 0)], L1, oct=4, dyn='ff')
    l.mel([('bsn', 0), ('va', 0), ('vc', 0), ('tbn', 0), ('hn1', 0)], L1, oct=3, dyn='ff')
    l.bass(['cb', 'cbsn', 'tba', 'btbn'], rhythm='q^ -q -q', dyn='ff', tone='altbar')
    l.chords(['hn3', 'hn5', 'hn7', 'vn2'], n=2, rhythm='-q q^ q^', dyn='f')
    l.timp('q -q -q', dyn='f', tone='alt')
    l.perc('bd', 'q -q -q', dyn='ff'); l.perc('cym', 'q -q -q', dyn='f')
    l.perc('tamb', '-q q q', dyn='f')
    l.hp(['vn1', 'fl', 'picc', 'ebcl', 'cl', 'tpt1'], 6, 8, '>', 'mf')

    # Variación: violín solo en scordatura (Freund Hein spielt auf)
    l = S.section(8, L1_CH)
    l.text('vn1', 0, 'Solo — Scordatura: wie eine Fiedel, grell')
    l.mel([('vn1', 0)], L1, oct=5, dyn='f', expr='kreischend', arts='')
    l.chords(['cl'], n=2, rhythm='-q q* q*', dyn='p')
    l.text(['vn2', 'va', 'vc', 'cb'], 0, 'pizz.')
    l.chords(['vn2', 'va'], n=2, rhythm='-q q* q*', dyn='p')
    l.bass(['vc', 'cb'], rhythm='q -q -q', dyn='mf', tone='altbar')
    l.bass('bsn', rhythm='q -q -q', dyn='p', tone='altbar')
    l.perc('tri', '-q q -q', dyn='pp')
    l = S.section(8, L2_CH)
    l.mel([('vn1', 0), ('ebcl', 0)], L2, oct=5, dyn='f')
    l.mel([('bsn', 0)], L2, oct=3, dyn='mf')
    l.chords(['vn2', 'va'], n=2, rhythm='-q q* q*', dyn='p')
    l.bass(['vc', 'cb'], rhythm='q -q -q', dyn='mf', tone='altbar')
    l.chords('hn3', n=2, rhythm='-q q> q>', dyn='mp')
    l.perc('tamb', '-q q q', dyn='p')
    l.hp(['vn1', 'ebcl', 'bsn'], 6, 8, '>', 'p')

    # Episodio pastoral: cencerros a lo lejos
    S.tempo(96, 'Langsamer. Wie aus weiter Ferne')
    p = S.section(16, PAST_CH)
    p.mel([('hn1', 0)], PAST, oct=3, dyn='p', expr='sehr zart, wie Naturlaut')
    p.mel([('fl', 0)], "rh. | rh. | rh. | rh. | rh. | rh. | rh. | rh. | 5h. | 3'h 2'q | 1'h 5q | 6h 4q | 3h 2q | 2h 5,q | 1h. | 1h.@",
          oct=5, dyn='pp', b=0)
    p.text(['vn1', 'vn2', 'va'], 0, 'con sord.')
    p.chords(['vn2', 'va'], n=2, dyn='ppp')
    p.chords('vn1', n=1, rng=(82, 89), dyn='ppp')
    p.bass('cb', dyn='ppp')
    p.perc('cow', ['e e -q e -e', '-q e e -q', 'e -e -q e e', '-h.', 'e e e -e -q', '-q -q e e'], dyn='pp')
    p.text('cow', 0, 'Herdenglocken — fern, unregelmäßig')
    p.arp(['hp'], (51, 79), unit='q', dyn='pp', b=(8, 16), shape='up')
    p.mel([('cel', 0)], "rh. | rh. | rh. | rh. | 1'h. | 2'h. | 3'h. | 1'h.", oct=5, b=8, dyn='pp')
    p.perc('tri', '-q -q q', b=(12, 16), dyn='ppp')
    rit(p, 14, 16, 96, 80, 'ritard.')
    S.measures[-1].barline = None

    # Ländler da capo (más rápido) y retransición
    S.tempo(126, 'Tempo del Ländler, frischer')
    l = S.section(8, L2_CH)
    l.text(['vn1', 'vn2', 'va'], 0, 'senza sord.')
    l.mel([('vn1', 0), ('cl', 0)], L2, oct=5, dyn='f')
    l.mel([('vc', 0), ('bsn', 0)], L2, oct=3, dyn='f')
    l.bass('cb', rhythm='q -q -q', dyn='f', tone='altbar')
    l.chords(['vn2', 'va', 'hn3'], n=2, rhythm='-q q> q>', dyn='mf')
    l.perc('bd', 'q -q -q', dyn='mf')
    l = S.section(8, L1_CH)
    l.mel([('vn1', 1), ('fl', 1), ('picc', 0), ('ebcl', 0), ('tpt1', 0)], L1, oct=4, dyn='ff')
    l.mel([('va', 0), ('vc', 0), ('tbn', 0), ('hn1', 0), ('bsn', 0)], L1, oct=3, dyn='ff')
    l.bass(['cb', 'cbsn', 'tba', 'btbn'], rhythm='q^ -q -q', dyn='ff', tone='altbar')
    l.chords(['hn3', 'hn5', 'hn7', 'vn2'], n=2, rhythm='-q q^ q^', dyn='f')
    l.timp('q -q -q', dyn='f', tone='alt')
    l.perc('bd', 'q -q -q', dyn='ff'); l.perc('cym', 'q -q -q', dyn='f'); l.perc('tamb', '-q q q', dyn='f')
    r = S.section(8, "I | I | I | I | V7 | V7 | V7 | V7", key=Key('Bb', 'major'))
    r.chords(['vn1', 'vn2', 'va'], n=2, trem=3, dyn='p', hp=[('<', 0, 4, 'f'), ('>', 4, 8, 'p')])
    r.bass(['vc', 'cb'], rhythm='q -q -q', dyn='p', tone='altbar')
    r.mel([('cl', 0)], "rh. | rh. | rq 5,q 1q | 3q 5q 1'q | 7h. | 2'h 1'q | 7q 5q 4q | 2q 7,q 5,q", oct=4, dyn='p')
    r.timp('h.%', b=(0, 4), dyn='pp', hp=('<', 'mf'), tone='dom')
    rit(r, 0, 8, 120, 150, 'accel. al Tempo I')

    # ================================================================= REPRISE
    S.tempo(150, 'Tempo I', unit='half', dot=True, shown=50)
    a = S.section(16, W_CH)
    a.gtext(0, 'A', weight='bold')
    a.mel([('vn1', 0), ('cl', 0)], W, oct=5, dyn='mf', hp=[('<', 8, 11, 'f'), ('>', 12, 16, 'mf')])
    a.counter('vc', (48, 64), rhythm='q q q', dyn='mf')
    a.bass('cb', rhythm='q -q -q', dyn='mf', tone='altbar')
    a.chords(['vn2', 'va'], n=2, rhythm='-q q* q*', dyn='mp')
    a.chords('hn3', n=2, rhythm='-q q* q*', dyn='mp')
    a.arp(['hp'], (58, 89), unit='e', dyn='mf')

    # parodia grotesca: el vals B se deforma (Mahler)
    g = S.section(16, WB_CH, key=Key('G', 'minor'))
    g.gtext(0, 'Grotesk', weight='bold')
    g.mel([('ebcl', 0), ('picc', 0), ('xyl', 0)], WB, oct=5, dyn='ff', expr='mit Parodie, frech',
          arts='')
    g.mel([('bsn', 0), ('cbsn', 0), ('tba', 0)], WB, oct=2, dyn='f', arts='*')
    g.text(['vn1', 'vn2', 'va', 'vc'], 0, 'col legno')
    g.chords(['vn1', 'vn2', 'va'], n=2, rhythm='-q q* q*', dyn='mf')
    g.bass(['vc', 'cb'], rhythm='q* -q -q', dyn='f', tone='altbar')
    g.perc('sd', 'q> e e e e', dyn='mf')
    g.perc('tamb', '-q q* q*', dyn='mf')
    g.perc('cym', 'q -q -q', b=(8, 16), dyn='f')
    g.perc('bd', 'q -q -q', dyn='f')
    g.chords(['tpt3'], n=2, rhythm='-q q^ q^', b=(8, 16), dyn='f')
    g.text('tpt3', 8, 'con sord.')
    g.chords(['hn1', 'hn3'], n=2, rhythm='q^ -q -q', b=(8, 16), dyn='ff', expr='gestopft')
    g.hit('tt', 15, 0, 'h.', '>', 'f')

    # el vals C regresa, con brío
    c = S.section(16, W3_CH, key=Key('Bb', 'major'))
    c.gtext(0, 'C', weight='bold')
    c.text(['vn1', 'vn2', 'va', 'vc'], 0, 'arco')
    c.text(['hn1', 'hn3'], 0, 'offen')
    c.mel([('vn1', 1, 'dbl'), ('fl', 1), ('ob', 1), ('cl', 0)], W3, oct=4, dyn='f', expr='con slancio',
          hp=[('<', 8, 11, 'ff'), ('>', 13, 16, 'f')])
    c.mel([('vc', 0), ('hn1', 0), ('va', 0)], W3, oct=3, dyn='f')
    c.bass(['cb', 'bsn', 'tba'], rhythm='q -q -q', dyn='f', tone='altbar')
    c.chords(['vn2', 'hn3', 'hn7'], n=2, rhythm='-q q* q*', dyn='mf')
    c.chords('tbn', n=2, rhythm='h.', b=(8, 16), dyn='mp')
    c.timp('q -q -q', b=(8, 16), dyn='mf')
    c.perc('tri', 'q -q -q', dyn='mf')
    c.hit('cym', 8, 0, 'h', '>', 'f'); c.hit('cym', 12, 0, 'h', '>', 'f')
    c.arp(['hp'], (58, 91), unit='e', dyn='f')

    # ================================================================= CODA
    S.tempo(168, 'Più mosso — Coda', unit='half', dot=True, shown=56)
    c = S.section(16, "I | I | V7 | V7 | I | I | V7 | V7 | I | IV | V7 | I | I | V7 | I | I", key=Key('Bb', 'major'))
    c.text(['vn1', 'vn2', 'va', 'vc'], 0, 'arco')
    c.text('tpt3', 0, 'senza sord.')
    frag = "rq 5,q 3q | 3h 2q | 2h. | 2q 1q 7,q | rq 5,q 3q | 3h 2q | 2h. | 2q 1q 7,q | 5h 1'q | 1'h 6q | 5h 3q | 3h. | 5q 1'q 3'q | 2'h 7q | 1'h. | 1'h."
    c.mel([('vn1', 0), ('fl', 1), ('ob', 0)], frag, oct=5, dyn='f', hp=[('<', 8, 14, 'fff')])
    c.mel([('vc', 0), ('bsn', 0), ('hn5', 0)], frag, oct=3, dyn='f')
    c.bass(['cb', 'cbsn', 'tba'], rhythm='q -q -q', dyn='f', tone='altbar')
    c.chords(['vn2', 'va'], n=2, rhythm='-q q q', dyn='f')
    c.chords(['hn1', 'hn3', 'hn7'], n=2, rhythm='-q q^ q^', dyn='f', b=(8, 16))
    c.chords(['tpt1', 'tpt3'], n=2, rhythm='q^ -q -q', dyn='f', b=(8, 16))
    c.chords('tbn', n=2, rhythm='h.', b=(8, 16), dyn='f', hp=('<', 'ff'))
    c.bass('btbn', rhythm='h.', b=(8, 16), dyn='f')
    c.timp('q -q -q', dyn='f', b=(0, 12)); c.timp('h.%', b=(12, 16), dyn='ff', hp=('<', 'fff'))
    c.perc('tri', 'q -q -q', dyn='f'); c.perc('tamb', '-q q q', b=(8, 16), dyn='f')
    for k in (0, 4, 8, 10, 12):
        crash(c, k, 0, 'ff', bd=True)
    c.perc('sd', 'h.%', b=(12, 16), dyn='mf', hp=('<', 'ff'))
    c.arp(['hp'], (58, 94), unit='e', b=(8, 16), dyn='ff')
    f = S.section(4, "I | I | I | I")
    for p in ('vn1', 'vn2', 'va', 'fl', 'picc', 'ob', 'cl', 'ebcl', 'hn1', 'hn3', 'hn5', 'hn7', 'tpt1', 'tpt3', 'tbn'):
        f.chords(p, n=2, rhythm='q^ -q -q', b=(0, 1), dyn='fff')
    f.bass(['vc', 'cb', 'bsn', 'cbsn', 'tba', 'btbn'], rhythm='q^ -q -q', b=(0, 1), dyn='fff')
    f.timp('q^ -q -q', b=(0, 1), dyn='fff')
    crash(f, 0, 0, 'fff', tt=True)
    f.text(['vn1', 'vn2', 'va', 'vc', 'cb'], 2, 'pizz.')
    f.chords(['vn1', 'vn2', 'va'], n=2, rhythm='q* -q -q', b=(2, 3), dyn='p')
    f.bass(['vc', 'cb'], rhythm='q* -q -q', b=(2, 3), dyn='p')
    S.measures[-1].rest_fermata = True
    S.measures[-1].barline = 'light-heavy'
