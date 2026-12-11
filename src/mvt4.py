"""IV. Finale: Marcia funebre — Allegro energico — Apoteosis (re menor → re mayor)."""
from engine import Key, DIV
from common import *
from mvt1 import MOTTO, MOTTO_CH, B as THEME_B, B_CH as THEME_B_CH

FANF = "5t 5t 5t 1'h. | 5t 5t 5t 3'q. 2'e 1'q | #7q. 6e 5h | 1'w"
FANF_CH = "i | i | V7 | i"
M = "5,q. 5,e 1h | 3q. 2e 1q 5,q | 6,q. 6,e 4h | 2q. 1e #7,h | 1'q. 1'e 6h | 4q. 3e 2q 1q | #7,h 2h | 1w"
M_CH = "i | i | iv | iio V | VI | iv iio | V7 | i"
TRIO = "3h 2q 1q | 2h. 5,q | 6,h 7,q 1q | 2w | 3h 4q 5q | 6h 5h | 4q 3q 2q 7,q | 1w"
TRIO_CH = "I | V | IV V | V | I | IV I | ii V7 | I"
F1 = "1e 1e 5e 5e 6e 5e 4e 3e | 2e #7,e 2e 4e 3q 1q | 4e 4e 1'e 1'e 2'e 1'e 7e 6e | 5q 3q 2q #7,q"
F1_CH = "i . iv i | V7 . i . | iv . VII7 . | III . V ."
F1B = "1e 1e 5e 5e 6e 5e 4e 3e | 2e #7,e 2e 4e 3q 1q | 4e 4e 1'e 1'e 2'e 1'e 7e 6e | 5e 4e 3e 2e 1h"
F1B_CH = "i . iv i | V7 . i . | iv . VII7 . | V7 . i ."
FM = "1e 1e 5e 5e 6e 5e 4e 3e | 2e 7,e 2e 4e 3q 1q | 4e 4e 1'e 1'e 2'e 1'e 7e 6e | 5q 3q 2q 7,q"
FM_CH = "I . IV I | V7 . I . | IV . V7 . | I . V ."
FMB = "1e 1e 5e 5e 6e 5e 4e 3e | 2e 7,e 2e 4e 3q 1q | 4e 4e 1'e 1'e 2'e 1'e 7e 6e | 5e 4e 3e 2e 1h"
FMB_CH = "I . IV I | V7 . I . | IV . V7 . | V7 . I ."
R = ("5q 5q 6q 5q | 4q 3q 2h | 2q 2q 3q 2q | 1q 7,q 1h | 1q 2q 3q 4q | 5h 6q 5q | 4q 3q 2q 7,q | 1w | "
     "3q 3q 4q 3q | 2q 3q 2h | 6q 6q 1'q 6q | 5h 3h | 4q 5q 6q 1'q | 5h 3h | 2h 7,h | 1w")
R_CH = "I | V7 | V7 | I | IV | I | ii V7 | I | vi | V7 | vi | iii | IV | Cad | V7 | I"
CH = "5h 1'h | 7h 6h | 5h 4h | 3h 2h | 5h 1'h | 2'h 3'h | 1'h 7h | 1'w"
CH_CH = "I . | V:3 vi | I:3 IV | Cad V | I . | V vi | IV V | I"
MOTTO_MAJ = "1h 3q. 2e | 1q 7,q 1q 5,q | 6,h. 5,q | 4,q. 3,e 2,h | 1w"
MOTTO_MAJ_CH = "I | V7 I | IV V | ii V7 | I"


def hammer(sec, bar, beat=0):
    sec.hit('ham', bar, beat, 'q', '^', 'fff')
    sec.hit('bd', bar, beat, 'h', '^', 'fff')
    sec.hit('cym', bar, beat, 'h', '>', 'fff')
    sec.hit('tt', bar, beat, 'w', '>', 'fff')
    sec.text('ham', bar, 'Hammerschlag', beat=beat, style=None, weight='bold')


def F_tutti(S, text, ch, key, d='ff', perc=True):
    s = S.section(4, ch, key=key)
    s.mel([('vn1', 1, 'dbl'), ('vn2', 0), ('fl', 1), ('picc', 0), ('ob', 0), ('ebcl', 0), ('cl', 0), ('tpt1', 0)],
          text, oct=4, dyn=d, arts='')
    s.mel([('va', 0), ('vc', 0), ('bsn', 0), ('hn5', 0), ('tbn', 0)], text, oct=3, dyn=d)
    s.bass(['cb', 'cbsn', 'tba', 'btbn'], rhythm='q^ q q^ q', dyn=d)
    s.chords(['hn1', 'hn3', 'hn7'], n=2, rhythm='-e e^ -e e^ -e e^ -e e^', dyn=dsh(d, -1))
    s.chords('tpt3', n=2, rhythm='q^ -q q^ -q', dyn=dsh(d, -1))
    s.timp('q^ -e e q^ -q', dyn=d)
    if perc:
        s.perc('sd', 'e> e e e e> e e e', dyn=dsh(d, -2))
        s.hit('cym', 0, 0, 'h', '>', d); s.hit('bd', 0, 0, 'q', '>', d)
    return s


def build(S):
    S.set_key('D', 'minor'); S.meter(4, 4)
    S.tempo(54, 'Lento. Marcia funebre — In gemessenem Schritt, streng. Wie ein Kondukt')
    # ================================================================= MARCHA FÚNEBRE
    s = S.section(4, FANF_CH)
    title(s, 'IV. Finale')
    S.measures[S.measures.index(S.measure_at(s.start))].page_break = True
    s.mel([('tpt1', 0)], FANF, oct=4, dyn='f', expr='Solo')
    s.chords(['vn2', 'va'], n=2, b=(2, 4), dyn='pp', trem=3)
    s.bass(['vc', 'cb'], b=(2, 4), dyn='pp')
    s.timp('q -q -h', b=(0, 2), dyn='p', tone='tonic')
    s.hit('tt', 3, 0, 'w', '', 'pp')
    s = S.section(2, "i | i")
    for p in ('vn1', 'vn2', 'va', 'fl', 'picc', 'ob', 'cl', 'ebcl', 'hn1', 'hn3', 'hn5', 'hn7', 'tpt1', 'tpt3', 'tbn'):
        s.chords(p, n=2, rhythm='q^ -q -h', b=(0, 1), dyn='fff')
    s.bass(['vc', 'cb', 'bsn', 'cbsn', 'tba', 'btbn'], rhythm='q^ -q -h', b=(0, 1), dyn='fff')
    crash(s, 0, 0, 'fff', tt=True)
    s.timp('q^ -q -h', b=(0, 1), dyn='fff')
    s.timp('h% q q', b=(1, 2), dyn='p', tone='tonic')
    s.perc('bd', 'q -q -h', b=(1, 2), dyn='pp')

    m = S.section(8, M_CH)
    m.gtext(0, 'Marcia', weight='bold')
    m.mel([('vn1', 0), ('vc', -1)], M, oct=4, dyn='p', expr='klagend, schwer',
          hp=[('<', 0, 4, 'mf'), ('<', 4, 6, 'f'), ('>', 6, 8, 'p')])
    m.chords(['vn2', 'va'], n=2, rhythm='q. e q q', dyn='pp')
    m.bass('cb', rhythm='q -q q -q', dyn='p')
    m.bass('bsn', rhythm='q -q q -q', dyn='p')
    m.chords(['hn3'], n=2, dyn='pp')
    m.timp('q -q q -q', dyn='pp', tone='root')
    m.perc('bd', 'q -q -h', dyn='ppp')
    m.counter('cl', (55, 70), rhythm='h h', dyn='pp', b=(4, 8))

    m = S.section(8, M_CH)
    m.mel([('hn1', 0), ('hn5', 0), ('tbn', 0)], M, oct=4, dyn='ff', expr='Schalltrichter auf!')
    m.mel([('vn1', 1), ('fl', 1), ('ob', 0), ('cl', 0)], M, oct=4, dyn='f')
    m.mel([('vc', 0), ('bsn', 0)], M, oct=3, dyn='f')
    m.chords(['vn2', 'va'], n=2, trem=3, dyn='f')
    m.chords(['hn3', 'hn7'], n=2, rhythm='q. e q q', dyn='f')
    m.chords(['tpt1', 'tpt3'], n=2, rhythm='q^ -q q^ -q', dyn='f')
    m.bass(['cb', 'cbsn', 'tba', 'btbn'], rhythm='q -q q -q', dyn='ff')
    m.timp('q -e. s q -q', dyn='ff')
    m.perc('bd', 'q -q q -q', dyn='f'); m.perc('sd', 'q% e. s q% e. s', dyn='mf')
    crash(m, 0, 0, 'ff'); crash(m, 4, 0, 'ff'); m.hit('tt', 7, 0, 'w', '>', 'ff')
    # mayor → menor (lema mahleriano)
    s = S.section(2, "I | i", key=Key('A', 'major'))
    s.chords(['tpt1', 'tpt3'], n=2, rhythm='w', b=(0, 1), dyn='ff', hp=('>', 'p'))
    s.chords(['ob'], n=2, rhythm='w', b=(1, 2), dyn='p')
    s.chords(['tpt1', 'tpt3'], n=2, rhythm='w', b=(1, 2), dyn='pp')
    s.timp('e. s e. s q q', b=(0, 1), dyn='f', tone='tonic')
    s.timp('q -q -h', b=(1, 2), dyn='p', tone='tonic')
    s.text(['tpt1', 'tpt3'], 1, 'gestopft')
    # trío de la marcha
    t = S.section(8, TRIO_CH, key=Key('Bb', 'major'))
    t.gtext(0, 'Trio — Etwas fließender', weight='bold')
    t.mel([('cl', 0)], TRIO, oct=4, dyn='p', expr='klagend', hp=[('<', 4, 6, 'mf'), ('>', 6, 8, 'p')])
    t.mel([('fl', 0)], "rw | rw | rw | rw | 3h 4q 5q | 6h 5h | 4q 3q 2q 7,q | 1w", oct=5, dyn='pp')
    t.text(['vn2', 'va', 'vc', 'cb'], 0, 'pizz.')
    t.chords(['vn2', 'va'], n=2, rhythm='-q q* -q q*', dyn='pp')
    t.bass(['vc', 'cb'], rhythm='q -q q -q', dyn='pp')
    t.arp(['hp'], (46, 74), unit='e', dyn='p')
    t.chords('hn3', n=2, dyn='ppp', b=(4, 8))
    rit(t, 6, 8, 60, 50)

    # ================================================================= ALLEGRO ENERGICO
    S.tempo(132, 'Allegro energico, ma non troppo. Heftig')
    a = S.section(4, F1_CH, key=Key('D', 'minor'))
    a.gtext(0, 'Allegro', weight='bold')
    a.text(['vn2', 'va', 'vc', 'cb'], 0, 'arco')
    a.mel([('vn1', 0), ('vn2', 0)], F1, oct=5, dyn='p', expr='agitato')
    a.chords('va', n=2, rhythm=pat(a, 'pulse16'), dyn='pp')
    a.bass(['vc', 'cb'], rhythm='q q q q', dyn='p')
    a.timp('q -q -h', dyn='pp')
    a = S.section(4, F1B_CH)
    a.mel([('vn1', 0), ('vn2', 0), ('fl', 0)], F1B, oct=5, dyn='mp', hp=('<', 'f'))
    a.chords('va', n=2, rhythm=pat(a, 'pulse16'), dyn='p', hp=('<', 'f'))
    a.bass(['vc', 'cb'], rhythm='q q q q', dyn='p', hp=('<', 'f'))
    a.chords(['hn1', 'hn3'], n=2, rhythm='q^ -q q^ -q', dyn='p', hp=('<', 'f'))
    a.perc('sd', 'w%', b=(2, 4), dyn='p', hp=('<', 'f'))
    F_tutti(S, F1, F1_CH, Key('D', 'minor'))
    F_tutti(S, F1B, F1B_CH, None)
    # transición: secuencia y primer martillazo
    for k in ('G', 'A'):
        a = S.section(4, F1_CH, key=Key(k, 'minor'))
        a.mel([('vn1', 0), ('ob', 0), ('cl', 0)], F1, oct=5, dyn='f')
        a.mel([('vc', 0), ('bsn', 0), ('hn5', 0)], F1, oct=3, dyn='f')
        a.bass('cb', rhythm='q q q q', dyn='f')
        a.chords(['vn2', 'va'], n=2, rhythm=pat(a, 'pulse16'), dyn='mf')
        a.chords(['hn1', 'hn3'], n=2, rhythm='q^ -q q^ -q', dyn='mf')
        a.perc('sd', 'e. s e. s q> q>', dyn='mf')
        a.timp('q -q q -q', dyn='mf')
    S.set_key('D', 'minor')
    a = S.section(4, "V7 | V7 | Vb9 | Vb9")
    a.chords(['vn1', 'vn2', 'va'], n=2, trem=3, dyn='f', hp=('<', 'fff'))
    a.bass(['vc', 'cb', 'bsn', 'cbsn'], trem=3, dyn='f', hp=('<', 'fff'))
    brass_tutti(a, 'f', rhythm=pat(a, 'motto'), hp=('<', 'fff'))
    a.timp('w%', dyn='f', hp=('<', 'fff'))
    a.perc('sd', 'w%', dyn='mf', hp=('<', 'ff')); a.perc('bd', 'w%', b=(2, 4), dyn='p', hp=('<', 'ff'))
    a.chords(['fl', 'picc', 'ob', 'cl', 'ebcl'], n=2, b=(2, 4), dyn='f', hp=('<', 'fff'))
    h = S.section(2, "VI | VI")
    for p in ('vn1', 'vn2', 'va', 'fl', 'picc', 'ob', 'cl', 'ebcl', 'hn1', 'hn3', 'hn5', 'hn7', 'tpt1', 'tpt3', 'tbn'):
        h.chords(p, n=2, rhythm='h^ -h', b=(0, 1), dyn='fff')
    h.bass(['vc', 'cb', 'bsn', 'cbsn', 'tba', 'btbn'], rhythm='h^ -h', b=(0, 1), dyn='fff')
    h.timp('h^ -h', b=(0, 1), dyn='fff')
    hammer(h, 0)
    h.chords(['vn2', 'va'], n=2, trem=3, b=(1, 2), dyn='p', hp=('>', 'ppp'))
    h.bass('cb', b=(1, 2), dyn='pp')

    # ================================================================= TEMA R (canción rusa, fa mayor)
    S.tempo(108, 'Un poco meno mosso. Cantabile, wie ein Volkslied')
    r = S.section(16, R_CH, key=Key('F', 'major'))
    r.gtext(0, 'B', weight='bold')
    r.mel([('vc', 0), ('hn1', 0)], R, oct=4, dyn='mf', expr='cantabile',
          hp=[('<', 8, 12, 'f'), ('>', 14, 16, 'mp')])
    r.text(['vn2', 'va', 'cb'], 0, 'pizz.')
    r.chords(['vn2', 'va'], n=2, rhythm='-q q* -q q*', dyn='p')
    r.bass('cb', rhythm='q -q q -q', dyn='p')
    r.arp(['hp'], (53, 81), unit='e', dyn='mp')
    r.counter('cl', (60, 74), rhythm='h h', dyn='p', b=(8, 16))
    r.chords('bsn', n=2, rng=(45, 60), dyn='pp')
    r = S.section(16, R_CH)
    r.text(['vn2', 'va', 'cb'], 0, 'arco')
    r.mel([('vn1', 1, 'dbl'), ('fl', 1), ('ob', 1), ('cl', 0)], R, oct=4, dyn='f', expr='largamente',
          hp=[('<', 8, 12, 'ff'), ('>', 14, 16, 'f')])
    r.mel([('vc', 0), ('va', 0), ('hn1', 0), ('hn5', 0)], R, oct=3, dyn='f')
    r.counter(['vn2'], (64, 79), rhythm='q q q q', dyn='mf')
    r.bass(['cb', 'bsn', 'tba'], rhythm='h h', dyn='f')
    r.chords(['hn3', 'hn7'], n=2, rhythm='h h', dyn='mf')
    r.chords(['tbn'], n=2, b=(8, 16), dyn='mp', hp=[('<', 8, 12, 'f'), ('>', 14, 16, 'mp')])
    r.timp('h h', b=(8, 16), dyn='mf')
    r.perc('tri', 'q -q q -q', b=(8, 12), dyn='mf')
    r.hit('cym', 12, 0, 'h', '>', 'ff')
    r.arp(['hp'], (53, 89), unit='s', dyn='f', b=(8, 16))
    # primer atisbo del coral, lejano
    c = S.section(8, CH_CH, key=Key('Bb', 'major'))
    c.gtext(0, 'Choral — aus weiter Ferne', weight='bold')
    c.mel([('tpt3', 0)], CH, oct=4, dyn='pp', expr='wie aus der Ferne', arts='_')
    c.text('tpt3', 0, 'con sord.')
    c.chords(['hn1', 'hn3'], n=2, dyn='pp')
    c.chords(['tbn'], n=2, rng=(48, 62), dyn='ppp')
    c.bass('tba', dyn='ppp')
    c.chords(['vn1', 'vn2'], n=2, rng=(74, 89), dyn='ppp', trem=3)
    c.hp(['hn1', 'hn3', 'tbn', 'tba', 'tpt3'], 4, 6, '<', 'p'); c.hp(['hn1', 'hn3', 'tbn', 'tba', 'tpt3'], 6, 8, '>', 'ppp')

    # ================================================================= DESARROLLO: LA BATALLA
    S.tempo(132, 'Tempo I. Grotesk marschierend')
    RM = "5q 5q 6q 5q | 4q 3q 2h | 2q 2q 3q 2q | 1q #7,q 1h | 1q 2q 3q 4q | 5h 6q 5q | 4q 3q 2q #7,q | 1w"
    RM_CH = "i | V7 | V7 | i | iv | i | iio V7 | i"
    g = S.section(8, RM_CH, key=Key('Bb', 'minor'))
    g.gtext(0, 'Durchführung', weight='bold')
    g.mel([('ebcl', 0), ('picc', 0), ('xyl', 0)], RM, oct=5, dyn='f', expr='frech, grotesk', arts='*')
    g.mel([('bsn', 0), ('cbsn', 0)], RM, oct=3, dyn='f', arts='*')
    g.text(['vn1', 'vn2', 'va', 'vc', 'cb'], 0, 'col legno')
    g.chords(['vn1', 'vn2', 'va'], n=2, rhythm='-e e* -e e* -e e* -e e*', dyn='mf')
    g.bass(['vc', 'cb'], rhythm='q* -q q* -q', dyn='f')
    g.perc('sd', 'e. s e. s e. s e. s', dyn='mf')
    g.perc('bd', 'q -q q -q', dyn='mf'); g.perc('cym', 'q -q q -q', dyn='mp')
    g.text('tpt3', 0, 'senza sord.')
    g.chords(['tpt3'], n=2, rhythm='-q q^ -q q^', dyn='mf')
    g = S.section(8, RM_CH)
    g.mel([('tpt1', 0), ('ob', 0), ('ebcl', 0)], RM, oct=4, dyn='ff', arts='>')
    g.mel([('tbn', 0), ('tba', 0), ('bsn', 0)], RM, oct=3, dyn='ff', arts='>')
    g.chords(['hn1', 'hn3', 'hn5', 'hn7'], n=2, rhythm='-e e^ -e e^ -e e^ -e e^', dyn='f', expr='gestopft')
    g.chords(['vn1', 'vn2', 'va'], n=2, rhythm='-e e* -e e* -e e* -e e*', dyn='f')
    g.bass(['vc', 'cb', 'cbsn'], rhythm='q* -q q* -q', dyn='ff')
    g.perc('sd', 'e. s e. s e. s e. s', dyn='f'); g.perc('bd', 'q -q q -q', dyn='f')
    g.perc('cym', 'q -q q -q', dyn='f'); g.perc('tamb', 'e e e e e e e e', dyn='mf')
    g.timp('q -q q -q', dyn='f')
    S.tempo(138, 'Tempo I. Wild')
    for k, d in (('Bb', 'f'), ('C', 'ff')):
        a = F_tutti(S, F1, F1_CH, Key(k, 'minor'), d=d)
        if k == 'Bb':
            a.text(['vn1', 'vn2', 'va', 'vc', 'cb'], 0, 'arco')
            a.text(['hn1', 'hn3', 'hn5', 'hn7'], 0, 'offen')
    # retorno cíclico del lema del primer movimiento
    S.set_key('D', 'minor')
    mo = S.section(5, MOTTO_CH)
    mo.gtext(0, 'Das Motto des I. Satzes', weight=None, style='italic')
    mo.mel([('tbn', 0), ('btbn', 0), ('hn1', 0), ('hn3', 0), ('hn5', 0), ('hn7', 0)], MOTTO, oct=3, dyn='fff',
           expr='Schalltrichter auf! Mit voller Kraft')
    mo.mel([('tba', -1), ('cbsn', -1), ('cb', -1)], MOTTO, oct=3, dyn='ff')
    mo.mel([('tpt1', 0), ('tpt3', 0)], MOTTO, oct=4, dyn='ff')
    mo.chords(['vn1', 'vn2', 'va'], n=2, trem=3, dyn='ff')
    mo.bass('vc', trem=3, dyn='ff')
    mo.chords(['fl', 'picc', 'ob', 'cl', 'ebcl'], n=2, rhythm='-q h q', dyn='f')
    mo.timp('q^ -e e q -q', dyn='ff')
    mo.perc('sd', 'w%', dyn='f')
    crash(mo, 0, 0, 'fff', tt=True); crash(mo, 2, 0, 'ff'); crash(mo, 4, 0, 'fff')
    s = S.section(2, "I | i", key=Key('A', 'major'))
    s.chords(['tpt1', 'tpt3', 'ob'], n=2, rhythm='w', b=(0, 1), dyn='fff', hp=('>', 'p'))
    s.chords(['tpt1', 'tpt3', 'ob'], n=2, rhythm='w', b=(1, 2), dyn='pp')
    s.timp('e. s e. s q q', b=(0, 1), dyn='ff', tone='tonic'); s.timp('q -q -h', b=(1, 2), dyn='p', tone='tonic')
    # tormenta sobre pedal y segundo martillazo
    S.set_key('D', 'minor')
    st = S.section(8, "V7 | V7 | Vb9 | Vb9 | viio7 | viio7 | Vb9 | Vb9", pedal=5)
    for bb in range(0, 8, 2):
        st.run(['vn1', 'fl'], bb, 0, 2, 69, 93, unit='s', dyn='f' if bb == 0 else None)
        st.run(['vn2', 'ob'], bb, 2, 2, 70, 89, unit='s', down=True, dyn='f' if bb == 0 else None)
        st.run(['va', 'cl'], bb + 1, 0, 2, 57, 77, unit='s', dyn='f' if bb == 0 else None)
        st.run(['vc', 'bsn'], bb + 1, 2, 2, 45, 65, unit='s', down=True, dyn='f' if bb == 0 else None)
    st.bass(['cb', 'cbsn'], trem=3, dyn='f', hp=('<', 'fff'))
    brass_tutti(st, 'f', rhythm=pat(st, 'motto'), hp=('<', 'fff'))
    st.timp('w%', dyn='f', hp=('<', 'fff'), tone='dom')
    st.perc('sd', 'w%', dyn='mf', hp=('<', 'ff')); st.perc('bd', 'w%', b=(4, 8), dyn='p', hp=('<', 'ff'))
    st.perc('scym', 'w%', b=(6, 8), dyn='p', hp=('<', 'fff'))
    h = S.section(2, "VI | VI")
    for p in ('vn1', 'vn2', 'va', 'fl', 'picc', 'ob', 'cl', 'ebcl', 'hn1', 'hn3', 'hn5', 'hn7', 'tpt1', 'tpt3', 'tbn'):
        h.chords(p, n=2, rhythm='h^ -h', b=(0, 1), dyn='fff')
    h.bass(['vc', 'cb', 'bsn', 'cbsn', 'tba', 'btbn'], rhythm='h^ -h', b=(0, 1), dyn='fff')
    h.timp('h^ -h', b=(0, 1), dyn='fff')
    hammer(h, 0)
    h.bass(['cb'], b=(1, 2), dyn='pp')
    # derrumbe: la marcha fúnebre se desintegra
    S.tempo(72, 'Plötzlich langsamer — zerfallend')
    z = S.section(6, "i | i | iv | iio V | i | i")
    z.mel([('bsn', 0)], "5,q. 5,e 1h | 3q. 2e 1q 5,q", oct=3, dyn='p')
    z.mel([('bcl', 0)], "6,q. 6,e 4h | 2q. 1e #7,h", oct=3, b=2, dyn='p')
    z.mel([('cbsn', 0)], "5,q. 5,e 1h | 5,w", oct=3, b=4, dyn='pp')
    z.bass('cb', dyn='ppp')
    z.timp('q -q -h', dyn='pp', tone='root')
    z.perc('bd', 'q -q -h', dyn='ppp')
    rit(z, 4, 6, 72, 60, 'morendo')

    # ================================================================= REEXPOSICIÓN
    S.tempo(132, 'Tempo I')
    a = F_tutti(S, F1, F1_CH, Key('D', 'minor'), 'ff')
    a.gtext(0, 'Reprise', weight='bold')
    F_tutti(S, F1B, F1B_CH, None)
    S.tempo(108, 'Meno mosso. Largamente')
    r = S.section(16, R_CH, key=Key('D', 'major'))
    r.mel([('vn1', 1, 'dbl'), ('vn2', 0), ('fl', 1), ('ob', 1), ('cl', 0), ('tpt1', 0)], R, oct=4, dyn='ff',
          hp=[('<', 8, 12, 'fff'), ('>', 14, 16, 'f')])
    r.mel([('va', 0), ('vc', 0), ('hn1', 0), ('hn5', 0), ('tbn', 0)], R, oct=3, dyn='ff')
    r.bass(['cb', 'bsn', 'cbsn', 'tba', 'btbn'], rhythm='h h', dyn='ff')
    r.chords(['hn3', 'hn7', 'tpt3'], n=2, rhythm='q q q q', dyn='f')
    r.timp('h h', dyn='f')
    r.mel([('bells', 0)], "5h 5h | rw | rw | rw | rw | rw | rw | rw | 3h 3h | rw | rw | rw | rw | rw | rw | rw", oct=4, dyn='f')
    r.perc('tri', 'q -q q -q', dyn='f')
    for k in (0, 4, 8, 12):
        crash(r, k, 0, 'ff')
    r.arp(['hp'], (50, 86), unit='s', dyn='ff')
    # último combate: tercer martillazo
    S.tempo(132, 'Tempo I. Mit äußerster Wucht')
    S.set_key('D', 'minor')
    st = S.section(4, "iv | Ger | V7 | Vb9")
    st.chords(['vn1', 'vn2', 'va'], n=2, trem=3, dyn='ff', hp=('<', 'fff'))
    st.bass(['vc', 'cb', 'bsn', 'cbsn'], trem=3, dyn='ff')
    brass_tutti(st, 'ff', rhythm=pat(st, 'motto'), hp=('<', 'fff'))
    st.chords(['fl', 'picc', 'ob', 'cl', 'ebcl'], n=2, dyn='ff')
    st.timp('w%', dyn='ff')
    st.perc('sd', 'w%', dyn='f', hp=('<', 'ff')); st.perc('bd', 'w%', dyn='mf', hp=('<', 'ff'))
    h = S.section(3, "VI | VI | VI")
    for p in ('vn1', 'vn2', 'va', 'fl', 'picc', 'ob', 'cl', 'ebcl', 'hn1', 'hn3', 'hn5', 'hn7', 'tpt1', 'tpt3', 'tbn'):
        h.chords(p, n=2, rhythm='h^ -h', b=(0, 1), dyn='fff')
    h.bass(['vc', 'cb', 'bsn', 'cbsn', 'tba', 'btbn'], rhythm='h^ -h', b=(0, 1), dyn='fff')
    h.timp('h^ -h', b=(0, 1), dyn='fff')
    hammer(h, 0)
    h.perc('tt', 'w%', b=(1, 2), dyn='mf', hp=('>', 'ppp'))
    S.measures[-1].rest_fermata = True
    h.gtext(2, 'Lange Pause', weight=None, style='italic')

    # ================================================================= NATURLAUT (recuerdo del I)
    S.tempo(52, 'Wie ein Naturlaut — sehr ruhig')
    nl = S.section(8, "V | V | V | V | V | V | V | V", key=Key('D', 'major'))
    A = Key('A', 'major')
    nl.notes('vn1', [(4 * i, 'w', ['A5']) for i in range(8)], dyn='pppp')
    nl.text('vn1', 0, 'flautando')
    nl.notes('vn2', [(4 * i, 'w', ['E5']) for i in range(8)], dyn='pppp')
    nl.notes('cb', [(4 * i, 'w', ['A1']) for i in range(8)], dyn='pppp')
    nl.mel([('tpt3', 0)], "5,q. 5,e 1q 5,q | 3h 1q. 5,e | 5,q. 5,e 1q 3q | 5w", oct=4, key=A, dyn='pp',
           expr='In weiter Ferne', b=1)
    nl.text('tpt3', 1, 'offstage')
    nl.mel([('cl', 0)], "rh 5'q 2'q~ | 2'h rh", oct=4, key=A, b=4, dyn='p', expr='Kuckuck')
    nl.mel([('picc', 0)], "5'e 6'e 5'e 3'e 5'h | rw", oct=5, key=A, b=6, dyn='pp', expr='wie ein Vogelruf')
    nl.mel([('fl', 0)], "rh 5'e 6'e 5'e 3'e | 5'w", oct=5, key=A, b=6, dyn='pp')
    nl.perc('cow', ['-h e e -q', '-w', 'e -e -q -h', '-w', '-q e e -h', '-w', '-h -q e e', '-w'], dyn='ppp')
    nl.timp('w%', b=(6, 8), dyn='pppp', tone='dom')
    nl.hp(['vn1', 'vn2'], 6, 8, '<', 'pp')

    # ================================================================= APOTEOSIS
    S.tempo(56, 'Molto tranquillo — wie aus einer anderen Welt')
    c = S.section(8, CH_CH, key=Key('D', 'major'))
    c.gtext(0, 'Choral', weight='bold')
    c.text(['vn1', 'vn2', 'va', 'vc'], 0, 'con sord.')
    c.mel([('vn1', 0)], CH, oct=5, dyn='pp', expr='sehr zart')
    c.chords(['vn2'], n=2, rng=(64, 79), dyn='ppp')
    c.chords(['va'], n=2, rng=(55, 69), dyn='ppp')
    c.bass(['vc', 'cb'], dyn='ppp')
    c.arp(['hp'], (50, 86), unit='e', dyn='pp')
    c.chords(['hn1', 'hn3'], n=2, b=(4, 8), dyn='ppp', hp=('<', 'p'))
    c.hp(['vn1', 'vn2', 'va', 'vc', 'cb'], 4, 8, '<', 'mf')
    rit(c, 6, 8, 56, 60, 'poco a poco animando', )

    S.tempo(64, 'Maestoso. Apoteosis — Mit höchster Pracht')
    c = S.section(8, CH_CH)
    c.gtext(0, 'Apoteosis', weight='bold')
    c.text(['vn1', 'vn2', 'va', 'vc'], 0, 'senza sord.')
    c.mel([('hn1', 0), ('hn3', 0), ('hn5', 0), ('hn7', 0), ('tbn', 0)], CH, oct=4, dyn='ff', expr='Schalltrichter auf!', arts='_')
    c.mel([('tpt1', 0), ('tpt3', 0)], CH, oct=4, dyn='ff', arts='_')
    c.mel([('bells', 0)], CH, oct=4, dyn='f')
    c.chords('org', n=3, rng=(57, 76), dyn='ff')
    c.bass('org', dyn='ff', dbl=True, rng=(38, 50))
    c.text('org', 0, 'Pleno organo')
    c.bass(['btbn', 'tba', 'cbsn', 'cb', 'bsn'], dyn='ff')
    c.arp(['vn1', 'vn2'], (67, 93), unit='s', dyn='f', shape='wave')
    c.arp(['va'], (55, 79), unit='s', dyn='f', shape='wave')
    c.chords(['fl', 'picc', 'ob', 'cl', 'ebcl'], n=2, dyn='f')
    c.bass('vc', rhythm='h h', dyn='ff')
    c.timp('w%', dyn='f', hp=[('<', 6, 8, 'ff')])
    crash(c, 0, 0, 'ff'); crash(c, 4, 0, 'ff')
    c.arp(['hp'], (50, 91), unit='s', dyn='ff')
    c = S.section(8, CH_CH)
    c.mel([('vn1', 1, 'dbl'), ('vn2', 1), ('fl', 1), ('picc', 0), ('ob', 1), ('cl', 1), ('ebcl', 0), ('tpt1', 1)],
          CH, oct=4, dyn='fff')
    c.mel([('hn1', 0), ('hn3', 0), ('hn5', 0), ('hn7', 0), ('tbn', 0), ('va', 0), ('vc', 0)], CH, oct=4, dyn='fff')
    c.mel([('bells', 0)], CH, oct=4, dyn='ff')
    c.mel([('glock', 0)], CH, oct=6, dyn='f')
    c.chords('org', n=3, rng=(57, 76), dyn='fff')
    c.bass('org', dyn='fff', dbl=True, rng=(38, 50))
    c.chords('tpt3', n=2, rhythm='q q q q', dyn='ff')
    c.bass(['btbn', 'tba', 'cbsn', 'cb', 'bsn'], dyn='fff')
    c.timp('w%', dyn='ff', hp=('<', 'fff'))
    for k in (0, 2, 4, 6):
        crash(c, k, 0, 'fff', tt=(k == 0))
    c.perc('scym', 'w%', b=(6, 8), dyn='f', hp=('<', 'fff'))
    c.arp(['hp'], (50, 91), unit='s', dyn='fff')
    rit(c, 6, 8, 64, 54, 'allargando')

    # ================================================================= TEMA B DEL I, TRANSFIGURADO
    S.tempo(80, 'Largamente, con tutta la forza — das Seitenthema des I. Satzes')
    tb = S.section(16, THEME_B_CH.replace('I | V7 | I vi | V | I | V7 |', 'I | V7 | I vi | V | I | ii7 . . V7 |'),
                   key=Key('D', 'major'))
    tb.mel([('vn1', 1, 'dbl'), ('vn2', 1), ('fl', 1), ('ob', 1), ('cl', 0), ('tpt1', 0)], THEME_B, oct=4, dyn='ff',
           hp=[('<', 8, 12, 'fff'), ('>', 14, 16, 'ff')])
    tb.mel([('va', 0), ('vc', 0), ('hn1', 0), ('hn5', 0), ('tbn', 0)], THEME_B, oct=3, dyn='ff', expr='Schalltrichter auf!')
    tb.bass(['cb', 'bsn', 'cbsn', 'tba', 'btbn'], rhythm='h h', dyn='ff')
    tb.chords(['hn3', 'hn7', 'tpt3'], n=2, rhythm='q q q q', dyn='f')
    tb.chords('org', n=3, rng=(57, 76), dyn='f', b=(8, 16))
    tb.bass('org', dyn='f', dbl=True, rng=(38, 50), b=(8, 16))
    tb.arp(['hp'], (50, 91), unit='s', dyn='ff')
    tb.timp('h h', dyn='f')
    for k in (0, 4, 8, 12):
        crash(tb, k, 0, 'ff' if k < 8 else 'fff')
    tb.perc('scym', 'w%', b=(11, 12), dyn='p', hp=('<', 'ff'))
    rit(tb, 14, 16, 80, 70, 'allargando')

    # ================================================================= EL LEMA EN MAYOR
    S.tempo(96, 'Moderato assai e molto maestoso')
    for i in range(2):
        mo = S.section(5, MOTTO_MAJ_CH, key=Key('D', 'major'))
        if i == 0: mo.gtext(0, 'Das Motto — verklärt', weight=None, style='italic')
        mo.mel([('vn1', 1), ('vn2', 0), ('fl', 1), ('ob', 1), ('cl', 0), ('tpt1', 0)], MOTTO_MAJ, oct=4, dyn='ff' if i == 0 else 'fff')
        mo.mel([('va', 0), ('vc', 0), ('hn1', 0), ('hn5', 0), ('tbn', 0), ('bsn', 0)], MOTTO_MAJ, oct=3, dyn='ff' if i == 0 else 'fff')
        mo.chords(['hn3', 'hn7', 'tpt3'], n=2, rhythm='q q q q', dyn='f')
        mo.bass(['cb', 'cbsn', 'tba', 'btbn'], rhythm='q -q q -q', dyn='ff')
        mo.timp('q -e. s q q', dyn='ff')
        mo.perc('sd', 'q e. s q e. s', dyn='f')
        mo.perc('bd', 'q -q q -q', dyn='f')
        crash(mo, 0, 0, 'ff'); crash(mo, 4, 0, 'fff')
        if i == 1:
            mo.chords('org', n=3, rng=(57, 76), dyn='ff')
            mo.bass('org', dyn='ff', dbl=True, rng=(38, 50))
            mo.mel([('bells', 0)], "1w | 5,h 1h | 4,h 5,h | 4,h 5,h | 1w", oct=4, dyn='ff')

    # ================================================================= PRESTO
    S.tempo(168, 'Presto')
    p = S.section(4, FM_CH, key=Key('D', 'major'))
    p.gtext(0, 'Presto', weight='bold')
    p.mel([('vn1', 0), ('vn2', 0), ('fl', 1), ('ob', 0)], FM, oct=5, dyn='f')
    p.mel([('va', 0), ('vc', 0), ('bsn', 0)], FM, oct=3, dyn='f')
    p.bass('cb', rhythm='q q q q', dyn='f')
    p.chords(['hn1', 'hn3'], n=2, rhythm='q^ -q q^ -q', dyn='f')
    p.timp('q -q q -q', dyn='f')
    p = S.section(4, FMB_CH)
    p.mel([('vn1', 1), ('vn2', 0), ('fl', 1), ('picc', 0), ('ob', 0), ('cl', 0), ('tpt1', 0)], FMB, oct=5, dyn='ff')
    p.mel([('va', 0), ('vc', 0), ('bsn', 0), ('hn5', 0), ('tbn', 0)], FMB, oct=3, dyn='ff')
    p.bass(['cb', 'cbsn', 'tba', 'btbn'], rhythm='q q q q', dyn='ff')
    p.chords(['hn1', 'hn3', 'hn7', 'tpt3'], n=2, rhythm='q^ -q q^ -q', dyn='ff')
    p.timp('q -q q -q', dyn='ff'); p.perc('sd', 'e e e e e e e e', dyn='f')
    crash(p, 0)
    p = S.section(8, "I | IV | V7 | I | I | IV | V7 | I")
    p.mel([('vn1', 1, 'dbl'), ('fl', 1), ('picc', 0), ('ob', 1), ('cl', 1), ('ebcl', 0), ('tpt1', 0)],
          "3h 5h | 6h 1'h | 2'h 7h | 1'w | 3'h 5'h | 6'h 1''h | 7'h 5'h | 1''w", oct=4, dyn='ff', hp=[('<', 4, 7, 'fff')])
    p.bass(['vc', 'cb', 'bsn', 'cbsn', 'tba', 'btbn'], rhythm='q^ q^ q^ q^', dyn='ff')
    p.chords(['vn2', 'va'], n=2, rhythm=pat(p, 'pulse16'), dyn='ff')
    brass_tutti(p, 'ff', rhythm='q^ -e e^ q^ -q', low=False, tpts=('tpt3',))
    p.chords('tbn', n=2, rhythm='h^ h^', dyn='ff')
    p.chords('org', n=3, rng=(57, 76), rhythm='h h', dyn='ff')
    p.bass('org', dyn='ff', dbl=True, rng=(38, 50))
    p.timp('q^ -e e q^ -e e', dyn='ff')
    for k in range(8):
        crash(p, k, 0, 'ff' if k < 4 else 'fff')
    p.perc('sd', 'w%', dyn='f', hp=('<', 'ff'))
    p.perc('tri', 'e e e e e e e e', dyn='f')
    p.perc('tamb', 'e e e e e e e e', b=(4, 8), dyn='f')
    p.mel([('bells', 0)], "1w | 4h 6h | 5h 5h | 1w | 1w | 4h 6h | 5h 5h | 1w", oct=4, dyn='ff')
    # acordes finales
    S.tempo(132, 'Molto meno mosso')
    f = S.section(4, "I | I | I | I")
    allp = ('vn1', 'vn2', 'va', 'fl', 'picc', 'ob', 'cl', 'ebcl', 'hn1', 'hn3', 'hn5', 'hn7', 'tpt1', 'tpt3', 'tbn')
    for pp in allp:
        f.chords(pp, n=2, rhythm=['q^ -q q^ -q', 'q^ -q q^ -q', 'w^', '-w'], b=(0, 3), dyn='fff')
    f.bass(['vc', 'cb', 'bsn', 'cbsn', 'tba', 'btbn'], rhythm=['q^ -q q^ -q', 'q^ -q q^ -q', 'w^', '-w'], b=(0, 3), dyn='fff')
    f.chords('org', n=3, rng=(57, 76), b=(0, 3), dyn='fff')
    f.bass('org', b=(0, 3), dyn='fff', dbl=True, rng=(38, 50))
    f.timp('q^ -q q^ -q', b=(0, 2), dyn='fff'); f.timp('w%', b=(2, 3), dyn='fff', ferm_last=True)
    crash(f, 0); crash(f, 1); crash(f, 2, 0, 'ffff', tt=True)
    f.hit('ham', 2, 0, 'q', '^', 'fff')
    f.mel([('bells', 0)], "1w | 1w | 1w@", oct=4, dyn='ff')
    for pp in allp:
        f.P(pp).events[-1].arts.add('@')
    for pp in ('vc', 'cb', 'bsn', 'cbsn', 'tba', 'btbn', 'org'):
        f.P(pp).events[-1].arts.add('@')
    S.measures[-1].rest_fermata = True
    S.measures[-1].barline = 'light-heavy'
