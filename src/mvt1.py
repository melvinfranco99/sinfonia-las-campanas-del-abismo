"""I. Andante lugubre — Allegro con fuoco (re menor)."""
from engine import Key, DIV
from common import *

# --------------------------------------------------------------- temas
MOTTO = "1h 3q. 2e | 1q #7,q 1q 5,q | 6,h. 5,q | 4,q. 3,e 2,h | 1w"
MOTTO_CH = "i | V7 i | iv V | iio V7 | i"
MOTTO_HC = "1h 3q. 2e | 1q #7,q 1q 5,q | 6,h. 5,q | 4,q. 3,e 2,h | #7,w"
MOTTO_HC_CH = "i | V7 i | iv V | iio V7 | V"

A1 = ("re 5,e 1e 2e 3q. 2e | 1q #7,e 1e 3h | re 4e 3e 4e 6q. 5e | 4q 3e 2e 3h | "
      "re 5e 6e 5e 1'q. 7e | 6q 5e 4e 2q #7,q | 1e 3e 5e 1'e 3'q. 2'e | 1'h #7h")
A1_CH = "i | i | iv | iio i | i VI | iv V | i | iv:3 V"
A2 = ("re 5,e 1e 2e 3q. 2e | 1q #7,e 1e 3h | re 4e 3e 4e 6q. 5e | 4q 3e 2e 3h | "
      "re 5e 6e 5e 3'q. 2'e | 1'q 7e 6e 5q 4q | 3q 2q #7,h | 1w")
A2_CH = "i | i | iv | iio i | i III | VI i:5 | i V7 | i"
AHEAD = "re 5,e 1e 2e 3q. 2e | 1q #7,e 1e 3h | re 4e 3e 4e 6q. 5e | 4q 3e 2e 3h"
AHEAD_CH = "i | i | iv | iio i"

T1 = "re 5,e 1e 2e 3q. 2e | re 6,e 2e 3e 4q. 3e | re #7,e 3e 4e 5q. 4e | re 1e 4e 5e 6q. 5e | re 2e 5e 6e 7q. 6e | 3'w"
T1_CH = "i | iio | V7 | iv | VII7 | III"
T2 = "5,q. 5,e 1q 3q | 5h. 3q | 4q. 4e 6q 1'q | 7w | 5q. 5e 1'q 3'q | 2'w"
T2_CH = "I:5 | I:5 | ii7 | V7 | I:5 | V7 | V7 | V7"

B = ("3h. 2e 1e | 2q 5h 4q | 3q. 2e 3q 6q | 5w | 3h. 2e 1e | 2q 1'h 7q | 6q. 5e 4q 2'q | 1'h. 7q | "
     "1'q. 7e 6q 5q | 4q. 3e 4q 6q | 5q. #4e 5q 1'q | 7h 2'h | 3'h. 2'e 1'e | 6q 2'h 1'q | 7q. 6e 5q 2q | 1w")
B_CH = ("I | V7 | I vi | V | I | ii7 . . V7 | IV ii7 | Cad . . V7 | "
        "I vi | IV | Cad | V7 | I | ii7 | V7 | I")
BM4 = "3h. 2e 1e | 2q 5h 4q | 3q. 2e 3q 6q | 5w"
BM4_CH = "i | V7 | i VI | V"

BC = ("1'h 7q 6q | 5h 3h | 4q 5q 6q 4q | 3w | 6h 5q 4q | 3h 1h | 2q 3q 4q #4q | 5w | "
      "1'h 7q 6q | 5q 4q 2q 7,q | 1h 7,h | 1w")
BC_CH = "I | I | IV | I | ii | I | ii V/V | V | I | I V7 | Cad V7 | I"
COD = "1e. 1s 1e. 1s 3q 5q | 1'h 5h | 4e. 4s 4e. 4s 6q 1'q | 7h 5h | 1'e. 1's 1'e. 1's 3'q 1'q | 6q 5q 4q 2q | 3w | 1w"
COD_CH = "I | I | IV | V7 | I | ii V7 | I | I"


def theme_A_soft(S, key, label=None):
    """A1 + A2 piano: cuerdas agitadas, clarinete dobla."""
    s = S.section(8, A1_CH, key=key)
    if label: s.gtext(0, label, weight='bold')
    s.mel([('vn1', 0), ('cl', 0)], A1, oct=5, dyn='p', expr='agitato', hp=[('<', 4, 6, None), ('>', 6, 8, 'p')])
    str_acc(s, 'pp', 'pulse8', hp=[('<', 4, 6, None), ('>', 6, 8, 'pp')])
    s.chords('bsn', n=2, rng=(45, 60), dyn='pp')
    s.chords('hn3', n=2, rhythm='h h', dyn='pp', b=(4, 8))
    s.timp('q -q -h', dyn='pp', b=(6, 8))
    s2 = S.section(8, A2_CH)
    s2.mel([('vn1', 0), ('fl', 0), ('cl', 0)], A2, oct=5, dyn='mp', hp=[('<', 4, 6, 'mf'), ('>', 6, 8, 'p')])
    s2.counter('vc', (48, 62), rhythm='h h', dyn='p', b=(4, 8))
    str_acc(s2, 'p', 'pulse8', vc=False)
    s2.bass('cb', rhythm='q q q q', dyn='p', b=(0, 4))
    s2.bass('cb', rhythm='q q q q', b=(4, 8))
    s2.chords('ob', n=2, dyn='pp', b=(4, 8))
    s2.chords(['hn1', 'hn3'], n=2, rhythm='h h', dyn='pp')
    s2.timp('q -q -h', dyn='p', b=(6, 8))
    return s, s2


def theme_A_tutti(S, key, d='ff'):
    s = S.section(8, A1_CH, key=key)
    s.mel([('vn1', 1, 'dbl'), ('vn2', 0), ('fl', 1), ('picc', 1), ('ob', 0), ('ebcl', 0), ('cl', 0), ('tpt1', 0)],
          A1, oct=5, dyn=d)
    s.mel([('va', 0), ('vc', 0), ('bsn', 0), ('hn5', 0), ('tbn', 0)], A1, oct=3, dyn=d)
    s.bass('cb', rhythm='q q q q', dyn=d)
    s.bass(['cbsn', 'tba', 'btbn'], rhythm=pat(s, 'stab13'), dyn=d)
    for h in ('hn1', 'hn3', 'hn7'):
        s.chords(h, n=2, rhythm='-e e^ -e e^ -e e^ -e e^', dyn=dsh(d, -1))
    s.chords('tpt3', n=2, rhythm='q^ -q q^ -q', dyn=dsh(d, -1))
    s.timp('q^ -e e q^ -q', dyn=d)
    s.perc('sd', 'q> e e q> e e', dyn=dsh(d, -2))
    crash(s, 0, 0, d, tt=False)
    crash(s, 4, 0, d)
    s2 = S.section(8, A2_CH)
    s2.mel([('vn1', 1, 'dbl'), ('vn2', 0), ('fl', 1), ('picc', 1), ('ob', 0), ('ebcl', 0), ('cl', 0), ('tpt1', 0)],
           A2, oct=5, dyn=d, hp=[('<', 5, 7, dsh(d, 1))])
    s2.mel([('va', 0), ('vc', 0), ('bsn', 0), ('hn5', 0), ('tbn', 0)], A2, oct=3, dyn=d)
    s2.bass('cb', rhythm='q q q q', dyn=d)
    s2.bass(['cbsn', 'tba', 'btbn'], rhythm=pat(s2, 'stab13'), dyn=d)
    for h in ('hn1', 'hn3', 'hn7'):
        s2.chords(h, n=2, rhythm='-e e^ -e e^ -e e^ -e e^', dyn=dsh(d, -1))
    s2.chords('tpt3', n=2, rhythm='q^ -q q^ -q', dyn=dsh(d, -1))
    s2.timp('q^ -e e q^ -q', dyn=d, b=(0, 7))
    s2.timp('w%', dyn=dsh(d, 1), b=(7, 8))
    s2.perc('sd', 'q> e e q> e e', dyn=dsh(d, -2), b=(0, 6))
    s2.perc('sd', 'w%', b=(6, 8), dyn=dsh(d, -1), hp=('<', d))
    crash(s2, 7, 0, dsh(d, 1), tt=True)
    return s, s2


def transition(S, key_minor, key_major, nxt_bpm):
    t = S.section(6, T1_CH, key=key_minor)
    t.mel([('vn1', 0), ('vn2', 0), ('ob', 0)], T1, oct=5, dyn='f', hp=[('<', 0, 5, 'ff')])
    t.mel([('vc', 0), ('bsn', 0)], T1, oct=3, dyn='f')
    t.bass('cb', rhythm='e e e e e e e e', dyn='f')
    t.chords('va', n=2, rng=(53, 69), rhythm=pat(t, 'pulse16'), dyn='mf', hp=('<', 'f'))
    t.chords(['cl', 'fl'], n=2, rhythm='-q h q', dyn='mf', b=(0, 5))
    t.chords(['hn1', 'hn3'], n=2, rhythm='q^ -q -h', dyn='f')
    t.timp('q -q q -q', dyn='mf', hp=('<', 'f'))
    t.perc('scym', 'w%', b=(4, 6), dyn='p', hp=('<', 'ff'))
    crash(t, 5, 0, 'ff', bd=True)
    t2 = S.section(8, T2_CH, key=key_major, pedal=5)
    t2.mel([('hn1', 0), ('hn5', 0), ('tpt1', 0)], T2, oct=4, dyn='ff', expr='marcato')
    t2.mel([('vn1', 1), ('fl', 1), ('picc', 0)], T2, oct=4, dyn='ff')
    brass_tutti(t2, 'f', rhythm='q. e q q', b=(0, 6), horns=('hn3', 'hn7'), tpts=('tpt3',))
    t2.chords(['vn2', 'va'], n=2, rhythm=pat(t2, 'pulse16'), b=(0, 6), dyn='f')
    t2.bass(['vc', 'cb', 'cbsn'], rhythm='e e e e e e e e', b=(0, 6), dyn='ff')
    t2.timp('q -e e q q', b=(0, 6), dyn='f', tone='dom')
    crash(t2, 0, 0, 'ff'); crash(t2, 4, 0, 'ff')
    t2.perc('tri', 'q -q q -q', b=(4, 6), dyn='f')
    # disolución: trémolo de cuerdas que se apaga
    t2.chords(['vn1', 'vn2', 'va'], n=2, trem=3, b=(6, 8), dyn='f', hp=('>', 'pp'))
    t2.bass('vc', trem=3, b=(6, 8), dyn='f', hp=('>', 'pp'))
    t2.timp('w%', b=(6, 8), dyn='mf', hp=('>', 'ppp'), tone='dom')
    t2.bass('cb', b=(6, 8), dyn='mf', hp=('>', 'ppp'))
    t2.chords('vn1', n=2, rng=(67, 86), b=(7, 8), ferm_last=True)
    rit(t2, 6, 8, 120, nxt_bpm + 6, 'molto rit.')
    return t, t2


def theme_B(S, key, big_bells=False, label=None):
    S.tempo(84, 'Poco meno mosso. Molto cantabile')
    b1 = S.section(16, B_CH, key=key)
    if label: b1.gtext(0, label, weight='bold')
    b1.mel([('vn1', 0)], B, oct=4, dyn='mf', expr='molto espressivo',
           hp=[('<', 0, 1, None), ('>', 1, 3, None), ('<', 8, 12, 'f'), ('>', 14, 16, 'p')])
    b1.mel([('vc', 0)], B, oct=3, dyn='mf')
    b1.chords('vn2', n=2, rng=(60, 76), dyn='p',
              hp=[('<', 8, 12, 'mf'), ('>', 14, 16, 'pp')])
    b1.chords('va', n=2, rng=(53, 67), rhythm='-e e* -e e* -e e* -e e*', dyn='p')
    b1.bass('cb', rhythm='q -q q -q', dyn='p')
    b1.text('cb', 0, 'pizz.')
    b1.arp(['hp'], (53, 79), unit='e', dyn='mp', b=(0, 8))
    b1.bass('hp', rhythm='h h', b=(0, 8), dyn='mp')
    b1.counter('hn1', (55, 70), rhythm='h h', dyn='p', expr='dolce', b=(8, 16))
    b1.chords('cl', n=2, dyn='pp', b=(0, 8))
    b1.chords('bsn', n=2, rng=(45, 60), dyn='pp')
    b1.chords('fl', n=2, rhythm='h h', dyn='p', b=(12, 14))
    b1.timp('w%', b=(11, 12), dyn='pp', hp=('<', 'mp'))
    # segunda exposición: tutti apasionado
    b2 = S.section(16, B_CH)
    b2.mel([('vn1', 1, 'dbl'), ('fl', 1), ('ob', 1), ('cl', 0)], B, oct=4, dyn='f', expr='appassionato',
           hp=[('<', 8, 12, 'ff'), ('>', 14, 16, 'p')])
    b2.mel([('vn2', 0), ('va', 0)], B, oct=4, dyn='f')
    b2.mel([('vc', 0), ('hn5', 0)], B, oct=3, dyn='f')
    b2.counter(['hn1'], (55, 72), rhythm='h h', dyn='mf', b=(0, 12))
    b2.chords('hn3', n=2, dyn='mp', b=(0, 12))
    b2.arp(['hp'], (48, 84), unit='s', dyn='f', b=(0, 12))
    b2.bass(['cb', 'bsn'], rhythm='h h', dyn='f')
    b2.text('cb', 0, 'arco')
    b2.chords('tpt3', n=2, rhythm='h h', dyn='mp', b=(8, 12), hp=('<', 'f'))
    b2.timp('h h', b=(8, 11), dyn='mf')
    b2.timp('w%', b=(11, 12), dyn='f', hp=('<', 'ff'))
    b2.chords('tbn', n=2, b=(10, 14), dyn='mf', hp=[('<', 10, 12, 'f'), ('>', 13, 14, 'mp')])
    b2.bass(['tba', 'cbsn'], b=(10, 14), dyn='mf')
    crash(b2, 12, 0, 'ff', bd=False)
    if big_bells:
        # momento mahleriano: 8 trompas, pabellones al aire
        b2.mel([('hn1', 0), ('hn3', 0), ('hn5', 0), ('hn7', 0)],
               "3'h. 2'e 1'e | 6q 2'h 1'q", oct=4, b=12, dyn='fff', expr='Schalltrichter auf!')
        b2.chords(['tpt1', 'tpt3'], n=2, rhythm='h. q', b=(12, 14), dyn='ff')
        b2.bass(['btbn', 'tba'], b=(12, 14), dyn='ff')
        b2.hit('tt', 12, 0, 'w', '>', 'f')
        b2.perc('bd', 'w%', b=(12, 14), dyn='mf', hp=('>', 'pp'))
    b2.chords(['ob', 'cl'], n=2, b=(14, 16), dyn='p', hp=('>', 'pp'))
    b2.chords(['vn1'], n=2, rng=(67, 84), b=(15, 16), dyn='p')
    rit(b2, 14, 16, 82, 70)
    return b1, b2


def closing(S, key):
    S.tempo(80, 'Tranquillo, quasi un corale')
    c = S.section(12, BC_CH, key=key)
    c.mel([('ob', 0), ('cl', -1)], BC, oct=5, dyn='p', expr='dolce, semplice',
          hp=[('<', 4, 7, 'mf'), ('>', 7, 8, 'p'), ('<', 8, 10, 'mp'), ('>', 10, 12, 'pp')])
    c.chords('bsn', n=2, rng=(45, 60), dyn='pp')
    c.chords(['hn1', 'hn3'], n=2, dyn='pp')
    c.counter('fl', (72, 86), rhythm='h h', dyn='pp', b=(4, 12))
    c.text(['vn2', 'va', 'vc', 'cb'], 0, 'pizz.')
    c.chords(['vn2', 'va'], n=2, rhythm='-q q* -q q*', dyn='pp')
    c.bass(['vc', 'cb'], rhythm='q -q q -q', dyn='pp')
    c.arp(['hp'], (53, 77), unit='q', dyn='p', b=(8, 12))
    rit(c, 10, 12, 80, 72)
    return c


def codetta(S, key):
    S.tempo(126, 'Tempo I')
    c = S.section(8, COD_CH, key=key)
    c.mel([('tpt1', 0), ('hn1', 0), ('hn5', 0)], COD, oct=4, dyn='ff', expr='marcatissimo')
    c.mel([('fl', 1), ('picc', 0), ('ob', 1), ('vn1', 1)], COD, oct=4, dyn='ff')
    c.chords(['vn2', 'va'], n=2, trem=3, dyn='f')
    c.bass(['vc', 'cb', 'bsn', 'cbsn'], rhythm='q q q q', dyn='ff')
    c.chords(['hn3', 'hn7', 'tpt3'], n=2, rhythm='q^ -q q^ -q', dyn='f')
    c.chords('tbn', n=2, rhythm='q^ -q q^ -q', dyn='f')
    c.bass(['btbn', 'tba'], rhythm='q^ -q q^ -q', dyn='f')
    c.timp('q -e e q q', dyn='ff', b=(0, 6))
    c.timp('w%', dyn='ff', b=(6, 7)); c.timp('q^ -q -h', b=(7, 8))
    crash(c, 0); crash(c, 4); crash(c, 7, 0, 'fff')
    c.perc('tri', 'e e e e e e e e', dyn='f', b=(4, 6))
    c.chords(['fl', 'ob', 'cl'], n=2, b=(6, 8), rhythm='w', dyn='ff')
    c.text(['vn2', 'va', 'vc', 'cb'], 0, 'arco')
    return c


def build(S):
    # ============================================================ INTRODUCCIÓN
    S.set_key('D', 'minor'); S.meter(4, 4)
    S.tempo(48, 'Andante lugubre')
    s = S.section(5, MOTTO_CH)
    title(s, 'I.', None)
    s.mel([('cl', 0)], MOTTO, oct=4, dyn='p', expr='dolente, sostenuto')
    s.mel([('bsn', 0)], MOTTO, oct=3, dyn='p')
    s.chords('vn2', n=2, rng=(57, 74), dyn='pp')
    s.text('vn2', 0, 'con sord.'); s.text('va', 0, 'con sord.')
    s.chords('va', n=2, rng=(50, 65), dyn='pp')
    s.bass('vc', dyn='pp'); s.bass('cb', dyn='ppp')
    s.timp('w%', b=(0, 1), dyn='pp', hp=('>', 'ppp'), tone='tonic')
    s.hit('tt', 0, 0, 'w', '', 'ppp')
    s.hp(['cl', 'bsn'], 2, 3, '<'); s.hp(['cl', 'bsn'], 3, 5, '>', 'pp')

    s = S.section(5, MOTTO_CH)
    s.mel([('vc', 0), ('va', 0)], MOTTO, oct=3, dyn='p', expr='sul G, dolente')
    s.text(['vc', 'va'], 0, 'senza sord.')
    s.chords('cl', n=2, dyn='pp'); s.chords('bsn', n=2, rng=(45, 60), dyn='pp')
    s.bass('cb', dyn='ppp')
    s.chords('hn3', n=2, b=(2, 5), dyn='ppp')
    s.hp(['vc', 'va'], 2, 3, '<', 'mp'); s.hp(['vc', 'va'], 3, 5, '>', 'pp')
    s.text('va', 4, 'con sord.')

    s = S.section(5, MOTTO_HC_CH)
    s.mel([('hn1', 0)], MOTTO_HC, oct=4, dyn='mp', expr='espressivo, dolente')
    s.chords('cl', n=2, dyn='pp')
    s.chords('bsn', n=2, rng=(45, 60), dyn='pp')
    s.chords('vn2', n=2, rng=(57, 74), dyn='pp')
    s.chords('va', n=2, rng=(50, 65), dyn='pp')
    s.bass('vc', dyn='pp'); s.bass('cb', dyn='ppp')
    s.chords('ob', n=2, b=(2, 5), dyn='pp', hp=[('<', 2, 3, None), ('>', 3, 5, 'ppp')])
    s.timp('w%', b=(4, 5), dyn='ppp', tone='dom')
    s.bass('hp', rhythm='w', b=(0, 5), dyn='p')

    # fanfarria lejana sobre pedal de La
    s = S.section(6, "V | V | V | V | V | V")
    A = Key('A', 'major')
    s.mel([('tpt3', 0)], "5,q. 5,e 1q 5,q | 3h 1q. 5,e | 5,q. 5,e 1q 3q | 5w", oct=4, key=A, dyn='pp',
          expr='In der Ferne — muy lejano (fuera de escena)')
    s.mel([('cl', 0)], "rh 5'q 2'q~ | 2'h rh", oct=4, key=A, b=3, dyn='p', expr='Wie ein Kuckucksruf')
    s.mel([('fl', 0)], "rh. 5'q | 2'h. rq", oct=4, key=A, b=4, dyn='pp')
    s.notes('vn1', [(0, 'w', ['A5']), (4, 'w', ['A5']), (8, 'w', ['A5']), (12, 'w', ['A5']), (16, 'w', ['A5']), (20, 'w', ['A5'])], dyn='ppp')
    s.text('vn1', 0, 'flautando, senza sord.')
    s.notes('vn2', [(0, 'w', ['A4']), (4, 'w', ['A4']), (8, 'w', ['A4']), (12, 'w', ['A4']), (16, 'w', ['E5']), (20, 'w', ['E5'])], dyn='ppp')
    s.notes('cb', [(0, 'w', ['A1']), (4, 'w', ['A1']), (8, 'w', ['A1']), (12, 'w', ['A1']), (16, 'w', ['A1']), (20, 'w', ['A1'])], dyn='ppp')
    s.timp('w%', b=(4, 6), dyn='ppp', tone='dom')
    s.perc('tri', 'q -q -h', b=(1, 2), dyn='ppp')

    # ascenso hacia el Allegro
    s = S.section(8, "i | i | III | III | i | VI | Ger | V7")
    s.mel([('vn1', 0), ('vc', -1)], "1h 3q. 2e | 1w | 3h 5q. 4e | 3w | 5h 1'q. 7e | 6w | #4h 6q. 5e | #7w@", oct=4,
          dyn='p', hp=[('<', 0, 7, 'ff')], expr='poco a poco crescendo')
    s.mel([('fl', 0), ('ob', 0)], "5h 1'q. 7e | 6w | #4h 6q. 5e | #7w@", oct=5, b=4, dyn='mf', hp=('<', 'ff'))
    s.chords(['vn2', 'va'], n=2, trem=3, dyn='pp', hp=('<', 'ff'), b=(0, 7))
    s.text(['vn2', 'va'], 0, 'senza sord.')
    s.chords(['vn2', 'va'], n=2, trem=3, b=(7, 8), ferm_last=True)
    s.bass(['cb', 'bsn'], dyn='pp', hp=('<', 'ff'), ferm_last=True)
    s.chords(['cl'], n=2, b=(2, 8), dyn='p', hp=('<', 'ff'), ferm_last=True)
    s.chords(['hn1', 'hn3'], n=2, b=(4, 8), dyn='p', hp=('<', 'ff'), ferm_last=True)
    s.chords(['tbn'], n=2, b=(6, 8), dyn='mf', hp=('<', 'fff'), ferm_last=True)
    s.bass(['tba', 'btbn', 'cbsn'], b=(6, 8), dyn='mf', hp=('<', 'fff'), ferm_last=True)
    s.chords(['tpt1', 'tpt3'], n=2, b=(7, 8), dyn='ff', ferm_last=True)
    s.timp('w%', b=(4, 8), dyn='pp', hp=('<', 'fff'), ferm_last=True)
    s.perc('scym', 'w%', b=(6, 8), dyn='pp', hp=('<', 'ff'), ferm_last=True)
    s.hit('cym', 7, 0, 'h', '>', 'ff')
    rit(s, 6, 8, 48, 40, 'allargando')

    # ============================================================ ALLEGRO — EXPOSICIÓN
    S.tempo(126, 'Allegro con fuoco')
    a, a2 = theme_A_soft(S, Key('D', 'minor'), label='Exposición')
    theme_A_tutti(S, Key('D', 'minor'))
    transition(S, Key('D', 'minor'), Key('F', 'major'), 84)
    theme_B(S, Key('F', 'major'))
    closing(S, Key('F', 'major'))
    codetta(S, Key('F', 'major'))

    # ============================================================ DESARROLLO
    # D1: el lema en los metales graves, sol menor y sib menor
    d = S.section(5, MOTTO_CH, key=Key('G', 'minor'))
    d.gtext(0, 'Desarrollo', weight='bold')
    d.mel([('tbn', 0), ('btbn', 0), ('bsn', 0)], MOTTO, oct=3, dyn='ff', expr='pesante')
    d.mel([('tba', -1), ('cbsn', -1)], MOTTO, oct=3, dyn='f')
    d.chords(['vn1', 'vn2', 'va'], n=2, trem=3, dyn='f', hp=('>', 'mp'))
    d.bass('cb', trem=3, dyn='f')
    d.bass('vc', rhythm=pat(d, 'pulse16'), dyn='f')
    d.timp('w%', b=(0, 1), dyn='ff', hp=('>', 'mf'), tone='tonic')
    d.timp('q -q q -q', b=(1, 5), dyn='mf')
    crash(d, 0, 0, 'ff', tt=True)
    d = S.section(5, MOTTO_CH, key=Key('Bb', 'minor'))
    d.mel([('hn1', 0), ('hn3', 0), ('hn5', 0), ('hn7', 0)], MOTTO, oct=4, dyn='fff', expr='Schalltrichter auf!')
    d.mel([('tbn', 0), ('vc', 0), ('bsn', 0)], MOTTO, oct=3, dyn='ff')
    d.chords(['vn1', 'vn2'], n=2, rhythm=pat(d, 'pulse16'), dyn='f')
    d.chords('va', n=2, rhythm=pat(d, 'pulse16'), dyn='f')
    d.chords(['tpt1', 'tpt3'], n=2, rhythm='q^ -q -h', dyn='ff')
    d.bass(['cb', 'tba', 'cbsn'], rhythm='h h', dyn='ff')
    d.timp('q^ -e e q -q', dyn='ff')
    d.chords(['fl', 'ob', 'cl'], n=2, rhythm='-q q> -q q>', dyn='f')
    crash(d, 0, 0, 'fff', tt=True)
    d.perc('sd', 'e. s e. s q> q>', dyn='f')

    # D2: la cabeza de A en ciclo de terceras menores
    for i, (k, dd) in enumerate([('C', 'mf'), ('Eb', 'f'), ('F#', 'f'), ('A', 'ff')]):
        d = S.section(4, AHEAD_CH, key=Key(k, 'minor'))
        if i % 2 == 0:
            d.mel([('vn1', 0), ('fl', 0)], AHEAD, oct=5, dyn=dd)
            d.mel([('va', 0), ('cl', 0)], "re 5,e 1e 2e 3q. 2e | 1q #7,e 1e 3h | re 4e 3e 4e 6q. 5e | 4q 3e 2e 3h",
                  oct=4, dyn=dsh(dd, -1))
        else:
            d.mel([('ob', 0), ('cl', 0), ('vn2', 0)], AHEAD, oct=5, dyn=dd)
            d.mel([('vc', 0), ('hn5', 0)], AHEAD, oct=3, dyn=dd)
        d.chords(['vn2' if i % 2 == 0 else 'vn1'], n=2, rhythm=pat(d, 'pulse16'), dyn=dsh(dd, -1),
                 rng=(62, 81))
        d.bass('cb', rhythm='q q q q', dyn=dd)
        d.chords(['hn1', 'hn3'], n=2, rhythm='-e e^ -e e^ -e e^ -e e^', dyn=dsh(dd, -1))
        d.timp('q -q q -q', dyn=dsh(dd, -1))
        if i >= 2:
            d.perc('sd', 'e e e e e e e e', dyn='mf', hp=('<', 'f'))
            d.chords(['tpt1', 'tpt3'], n=2, rhythm='q^ -q -h', dyn='f')
            d.bass(['tba', 'btbn'], rhythm='q^ -q -h', dyn='f')
        if i == 3:
            crash(d, 0, 0, 'ff')

    # D2b: episodio lírico — el tema B en lab mayor y mi mayor
    B8 = "3h. 2e 1e | 2q 5h 4q | 3q. 2e 3q 6q | 5w | 3h. 2e 1e | 2q 1'h 7q | 6q. 5e 4q 2'q | 1'h. 7q"
    B8_CH = "I | V7 | I vi | V | I | ii7 . . V7 | IV ii7 | Cad . . V7"
    S.tempo(76, 'Più tranquillo')
    e = S.section(8, B8_CH, key=Key('Ab', 'major'))
    e.mel([('hn1', 0)], B8, oct=4, dyn='mp', expr='Solo, sehr ausdrucksvoll', hp=[('<', 4, 6, 'mf'), ('>', 6, 8, 'p')])
    e.chords(['vn2', 'va'], n=2, dyn='pp', trem=0)
    e.bass(['vc', 'cb'], dyn='pp')
    e.arp(['hp'], (51, 80), unit='e', dyn='p')
    e.counter('cl', (60, 74), rhythm='h h', dyn='pp', b=(4, 8))
    e = S.section(8, B8_CH, key=Key('E', 'major'))
    e.mel([('vn1', 0), ('cel', 0)], B8, oct=5, dyn='p', expr='lontano, dolcissimo',
          hp=[('<', 4, 6, 'mp'), ('>', 6, 8, 'pp')])
    e.chords(['vn2', 'va'], n=2, dyn='ppp', trem=3)
    e.bass(['cb'], dyn='ppp')
    e.counter('vc', (48, 62), rhythm='h h', dyn='p')
    e.chords('fl', n=2, dyn='ppp', b=(4, 8))
    e.timp('w%', b=(7, 8), dyn='ppp', tone='dom')
    rit(e, 6, 8, 76, 112, 'accelerando')
    S.tempo(126, 'Tempo I')

    # D3: parodia grotesca del tema B (sib menor)
    d = S.section(8, BM4_CH + ' | ' + BM4_CH, key=Key('Bb', 'minor'))
    d.mel([('bsn', 0), ('cbsn', 0)], BM4, oct=3, dyn='mf', expr='grotesk, mit Humor')
    d.mel([('ebcl', 0), ('picc', 0), ('xyl', 0)], BM4, oct=5, b=4, dyn='ff', expr='schreiend!')
    d.bass(['vc', 'cb'], rhythm='q -q q -q', dyn='mf', arts='*')
    d.text(['vn2', 'va', 'vc', 'cb'], 0, 'pizz.')
    d.chords(['vn2', 'va'], n=2, rhythm='-q q* -q q*', dyn='mp')
    d.chords('cl', n=2, rhythm='-e e* -e e* -e e* -e e*', dyn='p')
    d.perc('sd', 'e* e* -e e* q* -q', dyn='p', b=(0, 4))
    d.perc('sd', 'e> e e> e e> e e> e', dyn='f', b=(4, 8))
    d.perc('cym', 'q> -q q> -q', dyn='mf', b=(4, 8))
    d.perc('bd', 'q -q q -q', dyn='mf', b=(4, 8))
    d.perc('tamb', '-e e -e e -e e -e e', dyn='mf', b=(4, 8))
    d.chords(['tbn'], n=2, rhythm='-q q^ -q q^', b=(4, 8), dyn='f')
    d.bass('tba', rhythm='q -q q -q', b=(4, 8), dyn='f')

    # D4: tormenta sobre pedal de dominante (re menor)
    S.set_key('D', 'minor')
    d = S.section(8, "V7 | V7 | Vb9 | Vb9 | viio7 | viio7 | V7 | Vb9", pedal=5)
    d.text(['vn1', 'vn2', 'va', 'vc'], 0, 'arco')
    for bb in range(0, 8, 2):
        d.run(['vn1', 'fl'], bb, 0, 2, 69, 93, unit='s', dyn='f' if bb == 0 else None)
        d.run(['vn2', 'ob'], bb, 2, 2, 70, 89, unit='s', down=True, dyn='f' if bb == 0 else None)
        d.run(['va', 'cl'], bb + 1, 0, 2, 57, 77, unit='s', dyn='f' if bb == 0 else None)
        d.run(['vc', 'bsn'], bb + 1, 2, 2, 45, 65, unit='s', down=True, dyn='f' if bb == 0 else None)
    d.bass(['cb', 'cbsn'], trem=3, dyn='f', hp=('<', 'ff'), b=(0, 8))
    brass_tutti(d, 'f', rhythm=pat(d, 'motto'), b=(0, 8), hp=('<', 'ff'), arts='')
    d.timp('w%', b=(0, 8), dyn='mf', hp=('<', 'ff'))
    d.perc('sd', 'w%', b=(4, 8), dyn='mf', hp=('<', 'ff'))
    d.perc('bd', 'w%', b=(6, 8), dyn='p', hp=('<', 'f'))
    # catástrofe
    d = S.section(2, "Ger | Ger")
    for p in ('vn1', 'vn2', 'va', 'fl', 'ob', 'cl', 'picc', 'ebcl'):
        d.chords(p, n=2, dyn='fff', trem=3 if p in ('vn1', 'vn2', 'va') else 0, ferm_last=True)
    d.bass(['vc', 'cb', 'bsn', 'cbsn'], dyn='fff', ferm_last=True)
    brass_tutti(d, 'fff', ferm=True)
    d.timp('w%', dyn='fff', ferm_last=True)
    d.hit('tt', 0, 0, 'w', '>', 'fff'); d.hit('cym', 0, 0, 'h', '>', 'fff')
    d.perc('bd', 'w%', dyn='ff', ferm_last=True)
    d.hit('ham', 0, 0, 'q', '^', 'fff')
    d.hp(['vn1', 'vn2', 'va', 'vc', 'cb'], 1, 2, '>')
    # G.P.
    g = S.section(1, "V")
    S.measures[-1].rest_fermata = True
    g.gtext(0, 'G.P.', weight='bold')

    # D5: retransición
    S.tempo(104, 'Poco più tranquillo — poco a poco accelerando')
    d = S.section(8, "i:5 | i:5 | i:5 | i:5 | i:5 | i:5 V7 | V7 | V7", pedal=5)
    d.timp('q -q -h', dyn='pp', tone='dom')
    d.mel([('cl', 0)], "1h 3q. 2e | 1w", oct=4, b=0, dyn='p')
    d.mel([('bsn', 0)], "1h 3q. 2e | 1w", oct=3, b=2, dyn='p')
    d.mel([('hn1', 0)], "1h 3q. 2e | 1q #7,q 2q #7,q", oct=4, b=4, dyn='mp')
    d.mel([('ob', 0)], "#7h 2'q. 1'e | #7w", oct=4, b=6, dyn='mf')
    d.chords(['vn2', 'va'], n=2, trem=3, dyn='pp', hp=[('<', 4, 8, 'f')])
    d.bass(['cb', 'vc'], dyn='pp', hp=[('<', 4, 8, 'f')])
    d.perc('sd', 'w%', b=(6, 8), dyn='pp', hp=('<', 'f'))
    rit(d, 0, 8, 104, 126, 'accel.')

    # ============================================================ REEXPOSICIÓN
    S.tempo(126, 'Tempo I (Allegro con fuoco)')
    s, s2 = theme_A_tutti(S, Key('D', 'minor'), 'ff')
    s.gtext(0, 'Reexposición', weight='bold')
    transition(S, Key('B', 'minor'), Key('D', 'major'), 84)
    theme_B(S, Key('D', 'major'), big_bells=True)
    closing(S, Key('D', 'major'))
    codetta(S, Key('D', 'major'))

    # ============================================================ CODA
    S.tempo(152, 'Più mosso')
    for k in ('D', 'G'):
        c = S.section(4, "i | i | i | i", key=Key(k, 'minor'))
        if k == 'D': c.gtext(0, 'Coda', weight='bold')
        c.mel([('vn1', 0), ('fl', 0), ('ob', 0)], "re 5,e 1e 2e 3q. 2e | 1q #7,e 1e 3h | re 5,e 1e 2e 3q. 2e | 1q #7,e 1e 3h",
              oct=5, dyn='f')
        c.mel([('vc', 0), ('bsn', 0), ('hn5', 0)], "re 5,e 1e 2e 3q. 2e | 1q #7,e 1e 3h | re 5,e 1e 2e 3q. 2e", oct=3, b=1, dyn='f')
        c.chords(['vn2', 'va'], n=2, rhythm=pat(c, 'pulse16'), dyn='mf', hp=('<', 'f'))
        c.bass('cb', rhythm='q q q q', dyn='f')
        c.timp('q -q q -q', dyn='f', tone='tonic')
        c.perc('sd', 'e e e e e e e e', dyn='mf', hp=('<', 'f'))
    S.set_key('D', 'minor')
    c = S.section(8, "i | iv | Ger | V7 | i | iv | V7 | i")
    c.mel([('vn1', 1, 'dbl'), ('fl', 1), ('picc', 0), ('ob', 1), ('cl', 1), ('tpt1', 0)],
          "1'h 3'q. 2'e | 1'h 6q. 5e | #4h 6q. 5e | #7h 2'h | 3'h 5'q. 4'e | 4'h 6q. 5e | #7h 2'h | 1'w",
          oct=4, dyn='ff', hp=[('<', 4, 7, 'fff')])
    c.bass(['vc', 'cb', 'bsn', 'cbsn', 'tba', 'btbn'], rhythm='q^ q^ q^ q^', dyn='ff')
    c.chords(['vn2', 'va'], n=2, trem=3, dyn='ff')
    brass_tutti(c, 'ff', rhythm='q^ -e e^ q^ -q', low=False, tpts=('tpt3',))
    c.chords('tbn', n=2, rhythm='h^ h^', dyn='ff')
    c.timp('q^ -e e q^ -e e', dyn='ff', b=(0, 7)); c.timp('w%', dyn='fff', b=(7, 8))
    crash(c, 0); crash(c, 2); crash(c, 4); crash(c, 6); crash(c, 7, 0, 'fff', tt=True)
    c.perc('sd', 'w%', dyn='f', hp=('<', 'ff'))
    # reminiscencia del tema B en menor
    S.tempo(72, 'Meno mosso — come un ricordo')
    c = S.section(8, BM4_CH + ' | ' + BM4_CH)
    c.mel([('vn1', 0), ('vc', -1)], BM4 + ' | ' + BM4, oct=4, dyn='p', expr='dolente',
          hp=[('<', 0, 2, 'mf'), ('>', 2, 4, 'p'), ('<', 4, 6, 'mf'), ('>', 6, 8, 'pp')])
    c.chords(['vn2', 'va'], n=2, dyn='pp', trem=3)
    c.bass('cb', dyn='pp')
    c.counter('cl', (57, 70), rhythm='h h', dyn='pp', b=(4, 8))
    c.chords('hn3', n=2, dyn='ppp', b=(0, 4))
    c.timp('w%', b=(7, 8), dyn='pp', tone='dom')
    rit(c, 6, 8, 72, 56)
    # Grave: el lema se hunde
    S.tempo(52, 'Grave')
    c = S.section(5, MOTTO_CH)
    c.mel([('tbn', 0), ('hn3', 0), ('hn7', 0)], MOTTO, oct=3, dyn='f', hp=[('>', 0, 5, 'pp')], expr='pesante, morendo')
    c.mel([('tba', 0), ('cbsn', 0)], "1w | 5,h 1h | 4,h 5,h | 4,h 5,h | 1w", oct=2, dyn='mf', hp=('>', 'ppp'))
    c.chords(['vn2', 'va'], n=2, dyn='p', hp=('>', 'ppp'))
    c.bass('vc', dyn='p', hp=('>', 'ppp'))
    c.timp('w%', b=(0, 1), dyn='p', hp=('>', 'pp'), tone='tonic')
    c.timp('w%', b=(4, 5), dyn='pp', hp=('>', 'pppp'), tone='tonic')
    c.hit('tt', 0, 0, 'w', '', 'pp')
    c2 = S.section(2, "i | i")
    c2.chords(['vn1', 'vn2', 'va'], n=2, rhythm='q* -q -h', b=(0, 1), dyn='pp')
    c2.text(['vn1', 'vn2', 'va', 'vc', 'cb'], 0, 'pizz.')
    c2.bass(['vc', 'cb'], rhythm='q* -q -h', b=(0, 1), dyn='pp')
    c2.timp('q -q -h', b=(0, 1), dyn='ppp', tone='tonic')
    S.measures[-1].rest_fermata = True
    S.measures[-1].barline = 'light-heavy'
