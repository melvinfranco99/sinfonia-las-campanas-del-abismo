"""III. Adagio lamentoso — Notturno (re bemol mayor)."""
from engine import Key, DIV
from common import *

H = "5h 6s 5s 4s 5s 1'q | 7h 6q 5q | 4q. 3e 6h | 6q 4q 2h | 3h. 5q | 1'h. b6q | b6q 5q 4q 2q | 1w"
H_CH = "I | V7:3 | IV | ii7 V7 | I | bVI | iv V7 | I"
H2 = "5h 6s 5s 4s 5s 3'q | 2'h 1'q 6q | #4q 6q 2'h | 1'h 7h | 1'h. 3'q | 4'q 3'q 2'q 1'q | 1'h 7h | 1'w"
H2_CH = "I | ii7 | V7/V | Vsus4 V7 | vi | IV . V7 . | Cad V7 | I"
N = "5h 3q 1q | 4h. 6q | 5h. 4q | 3w | 3h 1h | 2h. 4q | #7,h 2h | 1w"
N_CH = "i | iv | V7 | i | VI | iio | V7 | i"
CHOR = "3h 2h | 1h 4,h | 6,h 7,h | 1w | 3h 4h | 5h 3h | 2h 2h | 1w"
CHOR_CH = "I V | I IV | ii V | I | I IV | I vi | V V7 | I"
UNIT = "5h 6s 5s 4s 5s 1'q | 7h 6q 5q | 6h 1'h | 7h 2'h"
UNIT_CH = "I | V7:3 | vi | V7"
CATA = "[C,Eb,Gb,Bbb,Db,Fb,G,Bb,F]"


def build(S):
    S.set_key('Db', 'major'); S.meter(4, 4)
    S.tempo(44, 'Adagio lamentoso. Sehr langsam und noch zurückhaltend')
    # ---------------------------------------------------------------- introducción
    s = S.section(6, "I | vi | IV | V7 | I | I")
    title(s, 'III. Adagio lamentoso')
    S.measures[S.measures.index(S.measure_at(s.start))].page_break = True
    s.chords('va', n=2, rng=(53, 68), rhythm='h h', dyn='pp', expr='divisi, molto legato', slur=True)
    s.chords('vc', n=2, rng=(43, 58), rhythm='h h', dyn='pp', slur=True)
    s.bass('cb', dyn='ppp')
    s.mel([('cl', 0)], "rw | rw | rw | 5h 6s 5s 4s 5s 1'q | 1'w | rw", oct=4, dyn='p', expr='espressivo')
    s.hp(['va', 'vc'], 0, 2, '<'); s.hp(['va', 'vc'], 2, 4, '>', 'ppp')
    s.bass('hp', rhythm='w', b=(4, 6), dyn='p')
    # ---------------------------------------------------------------- H (cuerdas)
    a = S.section(8, H_CH)
    a.gtext(0, 'A', weight='bold')
    a.mel([('vn1', 0), ('vn2', -1)], H, oct=5, dyn='p', expr='molto espressivo, mit innigster Empfindung',
          hp=[('<', 0, 1, 'mp'), ('>', 1, 2, 'p'), ('<', 4, 6, 'mf'), ('>', 6, 8, 'p')])
    a.chords('va', n=2, rng=(53, 69), dyn='pp')
    a.counter('vc', (46, 60), rhythm='h h', dyn='p')
    a.bass('cb', dyn='pp')
    a.chords('hn3', n=2, dyn='ppp', b=(4, 8))
    a.arp(['hp'], (49, 77), unit='e', dyn='pp', b=(0, 4), shape='up', per=4 * DIV)
    a2 = S.section(8, H2_CH)
    a2.mel([('vn1', 0), ('vn2', -1)], H2, oct=5, dyn='mp',
           hp=[('<', 0, 3, 'f'), ('>', 4, 6, 'mp'), ('>', 6, 8, 'p')])
    a2.chords('va', n=2, rng=(53, 69), dyn='p', hp=[('<', 0, 3, 'mf'), ('>', 4, 8, 'pp')])
    a2.counter('vc', (46, 62), rhythm='h h', dyn='mp')
    a2.bass('cb', dyn='p')
    a2.chords(['cl', 'bsn'], n=2, dyn='pp', b=(0, 4), hp=[('<', 0, 3, 'p'), ('>', 3, 4, 'pp')])
    a2.chords(['hn1', 'hn3'], n=2, b=(2, 4), dyn='p', hp=[('<', 2, 3, 'mf'), ('>', 3, 4, 'p')])
    a2.timp('w%', b=(2, 3), dyn='pp', hp=('<', 'p'))
    # ---------------------------------------------------------------- H en violonchelos y trompa
    b = S.section(8, H_CH)
    b.mel([('vc', 0), ('hn1', 0)], H, oct=4, dyn='mf', expr='breit, warm',
          hp=[('<', 4, 6, 'f'), ('>', 6, 8, 'mp')])
    b.counter('vn1', (74, 89), rhythm='h h', dyn='mp')
    b.counter('fl', (74, 89), rhythm='h h', dyn='p', b=(4, 8))
    b.chords('vn2', n=2, rng=(63, 79), rhythm='-e e -e e -e e -e e', dyn='p')
    b.chords('va', n=2, rng=(53, 69), rhythm='-e e -e e -e e -e e', dyn='p')
    b.bass('cb', rhythm='h h', dyn='mp')
    b.bass('bsn', dyn='p')
    b.arp(['hp'], (49, 84), unit='s', dyn='p', b=(4, 8))
    b2 = S.section(8, H2_CH)
    b2.mel([('vc', 0), ('hn1', 0), ('va', 0)], H2, oct=4, dyn='f',
           hp=[('<', 0, 3, 'ff'), ('>', 4, 8, 'p')])
    b2.mel([('vn1', 0), ('ob', 0)], H2, oct=5, dyn='f', b=0, hp=[('<', 0, 3, 'ff'), ('>', 4, 8, 'p')])
    b2.chords('vn2', n=2, rng=(63, 79), rhythm='-e e -e e -e e -e e', dyn='mf')
    b2.bass(['cb', 'bsn'], rhythm='h h', dyn='f')
    b2.chords(['hn3', 'hn5'], n=2, dyn='mf', b=(0, 4), hp=('<', 'f'))
    b2.chords('tbn', n=2, dyn='p', b=(1, 4), hp=('<', 'mf'))
    b2.bass('tba', dyn='p', b=(1, 4))
    b2.timp('w%', b=(2, 4), dyn='p', hp=('<', 'f'))
    b2.hit('scym', 2, 0, 'w', '', 'pp'); b2.perc('scym', 'w%', b=(2, 3), dyn='pp', hp=('<', 'f'))
    rit(b2, 6, 8, 44, 34, 'ritardando')

    # ================================================================= NOTTURNO
    S.tempo(40, 'Notturno. Più lento, misterioso')
    n = S.section(8, N_CH, key=Key('Bb', 'minor'))
    n.gtext(0, 'B — Notturno', weight='bold')
    n.mel([('eh', 0)], N, oct=4, dyn='p', expr='lamentoso, sehr ausdrucksvoll',
          hp=[('<', 0, 2, 'mp'), ('>', 2, 4, 'p'), ('<', 4, 6, 'mp'), ('>', 6, 8, 'pp')])
    n.text(['vn1', 'vn2', 'va'], 0, 'con sord.')
    n.chords(['vn2'], n=2, rng=(58, 74), dyn='ppp')
    n.chords('va', n=2, rng=(50, 65), dyn='ppp')
    n.text(['vc', 'cb'], 0, 'pizz.')
    n.bass(['vc', 'cb'], rhythm='q -q -h', dyn='pp')
    n.arp(['hp'], (58, 82), unit='q', dyn='pp', shape='wave')
    n.perc('cow', ['-h e e -q', '-w', 'e -e -q -h', '-w', '-q e e -h', '-w', '-h -q e e', '-w'], dyn='ppp')
    n.text('cow', 0, 'Herdenglocken in weiter Entfernung')
    n2 = S.section(8, N_CH)
    n2.text('vn1', 0, 'Solo, senza sord.')
    n2.mel([('vn1', 0)], N, oct=5, dyn='mp', expr='Solo — dolente',
           hp=[('<', 0, 2, 'mf'), ('>', 2, 4, 'p'), ('<', 4, 6, 'mf'), ('>', 6, 8, 'pp')])
    n2.counter('cl', (55, 70), rhythm='h h', dyn='pp')
    n2.chords('vn2', n=2, rng=(58, 74), dyn='ppp')
    n2.chords('va', n=2, rng=(50, 65), dyn='ppp')
    n2.bass(['vc', 'cb'], rhythm='q -q -h', dyn='pp')
    n2.counter('cel', (74, 86), rhythm='q q q q', dyn='pp', b=(4, 8))
    n2.perc('cow', ['-w', '-q e e -h', '-w', 'e e -q -h', '-w', '-w', '-h e e -q', '-w'], dyn='ppp')
    n2.perc('tri', '-h q -q', b=(4, 6), dyn='ppp')
    # coral de metales
    c = S.section(8, CHOR_CH, key=Key('Gb', 'major'))
    c.gtext(0, 'Choral — wie aus der Ferne', weight='bold')
    c.mel([('hn1', 0)], CHOR, oct=4, dyn='pp', expr='sehr zart, gebunden', arts='_')
    c.chords(['hn3'], n=2, dyn='pp')
    c.chords(['tbn'], n=2, rng=(48, 63), dyn='pp')
    c.bass(['btbn'], dyn='pp', rng=(34, 50))
    c.bass(['tba'], dyn='ppp')
    c.arp(['hp'], (54, 78), unit='q', dyn='pp', b=(4, 8))
    c.text(['vc', 'cb'], 4, 'arco')
    c.bass(['cb'], dyn='ppp', b=(4, 8))
    c.hp(['hn1', 'hn3', 'tbn', 'btbn', 'tba'], 4, 6, '<', 'p'); c.hp(['hn1', 'hn3', 'tbn', 'btbn', 'tba'], 6, 8, '>', 'ppp')

    # el lamento vuelve, ahora apasionado
    S.tempo(42, 'Etwas bewegter, leidenschaftlich')
    n3 = S.section(8, N_CH, key=Key('Bb', 'minor'))
    n3.text(['vn1', 'vn2', 'va'], 0, 'senza sord.')
    n3.text(['vc', 'cb'], 0, 'arco')
    n3.mel([('vn1', 0), ('vn2', -1)], N, oct=5, dyn='mf', expr='appassionato',
           hp=[('<', 0, 2, 'f'), ('>', 2, 4, 'mp'), ('<', 4, 6, 'ff'), ('>', 6, 8, 'p')])
    n3.mel([('hn1', 0), ('vc', 0)], N, oct=3, dyn='mf')
    n3.chords('va', n=2, rng=(53, 67), rhythm='-e e -e e -e e -e e', dyn='mp')
    n3.bass('cb', dyn='mf')
    n3.chords(['cl', 'bsn'], n=2, dyn='p', hp=[('<', 4, 6, 'mf'), ('>', 6, 8, 'pp')])
    n3.chords(['hn3', 'hn5'], n=2, b=(4, 7), dyn='p', hp=('<', 'f'))
    n3.timp('w%', b=(4, 6), dyn='pp', hp=('<', 'mf'))
    n3.arp(['hp'], (46, 82), unit='s', dyn='mf', b=(4, 8))
    n4 = S.section(4, "VI | iv | V7 | V7")
    n4.mel([('ob', 0), ('cl', 0)], "3h 1h | 4h. 6q | 5h #7h | 2'w@", oct=4, dyn='p', expr='sospirando')
    n4.chords(['vn2', 'va'], n=2, dyn='pp', hp=('>', 'ppp'))
    n4.bass(['vc', 'cb'], dyn='pp', hp=('>', 'ppp'))
    rit(n4, 2, 4, 40, 32)

    # ================================================================= INTENSIFICACIÓN
    S.tempo(48, 'Allmählich drängend, poco a poco più mosso')
    dyns = ['p', 'mf', 'f']
    for i, k in enumerate(['Db', 'F', 'A']):
        u = S.section(4, UNIT_CH, key=Key(k, 'major'))
        if i == 0:
            u.gtext(0, 'C', weight='bold')
            u.text(['vn1', 'vn2', 'va'], 0, 'senza sord.')
        d = dyns[i]
        u.mel([('vn1', 0), ('vc', -1)], UNIT, oct=5 if i < 2 else 4, dyn=d, hp=('<', dsh(d, 1)))
        u.chords(['vn2', 'va'], n=2, trem=3, dyn=dsh(d, -1), hp=('<', d))
        u.bass('cb', dyn=d)
        if i >= 1:
            u.mel([('fl', 0), ('ob', 0), ('cl', 0)], UNIT, oct=5, dyn=d)
            u.chords(['hn1', 'hn3'], n=2, dyn=dsh(d, -1), hp=('<', d))
            u.bass('bsn', dyn=d)
        if i >= 2:
            u.chords(['tpt1', 'tpt3', 'tbn'], n=2, dyn='mf', hp=('<', 'ff'))
            u.bass(['tba', 'btbn'], dyn='mf', hp=('<', 'ff'))
            u.timp('w%', dyn='mf', hp=('<', 'ff'))
            u.perc('scym', 'w%', b=(2, 4), dyn='p', hp=('<', 'ff'))
            u.perc('bd', 'w%', b=(2, 4), dyn='pp', hp=('<', 'f'))
        rit(u, 0, 4, 48 + 2 * i, 50 + 2 * i, None)

    # ================================================================= CLÍMAX
    S.tempo(42, 'Höhepunkt. Mit höchster Kraft — Breit')
    x = S.section(8, H_CH, key=Key('Db', 'major'))
    x.gtext(0, 'D', weight='bold')
    melx = [('vn1', 0, 'dbl'), ('vn2', -1), ('fl', 0), ('picc', 0), ('ob', 0), ('ebcl', -1), ('cl', -1), ('tpt1', -1)]
    x.mel(melx, H, oct=5, dyn='ff', hp=[('<', 4, 6, 'fff')])
    x.mel([('va', 0), ('vc', 0), ('hn1', 0), ('hn5', 0), ('tbn', 0)], H, oct=4, dyn='ff', expr='Schalltrichter auf!')
    x.bass(['cb', 'bsn', 'cbsn', 'tba', 'btbn'], dyn='ff')
    x.chords(['hn3', 'hn7', 'tpt3'], n=2, rhythm='h h', dyn='f')
    x.timp('w%', dyn='f', hp=[('<', 4, 6, 'ff')])
    x.arp(['hp'], (44, 91), unit='s', dyn='ff')
    crash(x, 0, 0, 'ff', tt=True); crash(x, 4, 0, 'fff')
    x2 = S.section(7, "I | ii7 | V7/V | Vsus4 V7 | vi | IV . V7 . | Cad V7")
    H2a = "5h 6s 5s 4s 5s 3'q | 2'h 1'q 6q | #4q 6q 2'h | 1'h 7h | 1'h. 3'q | 4'q 3'q 2'q 1'q | 1'h 7h"
    x2.mel(melx, H2a, oct=5, dyn='fff')
    x2.mel([('va', 0), ('vc', 0), ('hn1', 0), ('hn5', 0), ('tbn', 0)], H2a, oct=4, dyn='fff')
    x2.bass(['cb', 'bsn', 'cbsn', 'tba', 'btbn'], dyn='fff')
    x2.chords(['hn3', 'hn7', 'tpt3'], n=2, rhythm='h h', dyn='ff')
    x2.timp('w%', dyn='ff')
    x2.arp(['hp'], (44, 91), unit='s', dyn='ff')
    crash(x2, 0, 0, 'fff'); crash(x2, 4, 0, 'fff')
    x2.perc('bd', 'w%', b=(5, 7), dyn='f', hp=('<', 'fff'))
    rit(x2, 5, 7, 42, 34, 'allargando')
    # LA CATÁSTROFE: acorde de nueve sonidos
    S.tempo(36, 'Sehr breit')
    k = S.section(2, f"{CATA} | {CATA}")
    k.gtext(0, 'Katastrophe', weight='bold')
    for p in ('vn1', 'vn2', 'va'):
        k.chords(p, n=3, trem=3, dyn='fff')
    for p in ('fl', 'picc', 'ob', 'eh', 'ebcl', 'cl', 'bcl', 'bsn'):
        k.chords(p, n=2, dyn='fff')
    for p in ('hn1', 'hn3', 'hn5', 'hn7', 'tpt3', 'tbn'):
        k.chords(p, n=2, dyn='fff')
    k.notes('tpt1', [(0, 'w', ['A5']), (4, 'w', ['A5'])], dyn='fff')
    k.bass(['vc', 'cb', 'cbsn', 'tba', 'btbn'], dyn='fff', trem=0)
    k.timp('w%', dyn='fff')
    k.hit('tt', 0, 0, 'w', '>', 'fff'); k.hit('cym', 0, 0, 'h', '>', 'fff'); k.hit('ham', 0, 0, 'q', '^', 'ff')
    k.perc('bd', 'w%', dyn='fff', hp=('>', 'mf'))
    k.perc('scym', 'w%', dyn='ff', hp=('>', 'p'))
    k.hp(['vn1', 'vn2', 'va', 'fl', 'picc', 'ob', 'eh', 'ebcl', 'cl', 'bcl', 'bsn', 'hn1', 'hn3', 'hn5', 'hn7', 'tpt3', 'tbn',
          'vc', 'cb', 'cbsn', 'tba', 'btbn'], 1, 2, '>')
    # la trompeta sola, y la luz
    k2 = S.section(4, "bVI | I | I | I")
    k2.notes('tpt1', [(0, 'w', ['A5']), (4, 'w', ['Ab5'])], dyn='ff')
    k2.hp('tpt1', 0, 2, '>', 'pp')
    k2.text(['vn1', 'vn2', 'va'], 1, 'con sord.')
    k2.chords(['vn1'], n=2, rng=(72, 89), b=(1, 4), dyn='ppp')
    k2.chords(['vn2', 'va'], n=2, b=(1, 4), dyn='ppp')
    k2.bass('cb', b=(1, 4), dyn='pppp')
    k2.chords(['hn3'], n=2, b=(2, 4), dyn='ppp')
    k2.timp('w%', b=(0, 1), dyn='p', hp=('>', 'pppp'), tone='tonic')

    # ================================================================= EPÍLOGO
    S.tempo(40, 'Wie ein Nachklang')
    e = S.section(8, "I | IV | I | I | I | bVI | iv | I")
    e.mel([('fl', 0)], "5h 6s 5s 4s 5s 1'q | 1'w | rw | rw", oct=5, dyn='pp', expr='zögernd')
    e.mel([('cl', 0)], "5h 6s 5s 4s 5s 1'q | 1'w", oct=4, b=2, dyn='pp')
    e.mel([('hn1', 0)], "5h 6s 5s 4s 5s 1'q | 1'h. b6q | b6q 5q 4q 2q | 1w", oct=4, b=4, dyn='p', expr='espressivo')
    e.chords(['vn2', 'va'], n=2, dyn='ppp')
    e.bass(['vc', 'cb'], dyn='ppp')
    e.chords('vn1', n=2, rng=(72, 89), dyn='ppp')
    e.arp(['hp'], (49, 77), unit='q', dyn='pp', b=(4, 8))
    e2 = S.section(4, "IV | iv | I | I")
    e2.mel([('vn1', 0)], "1'w | b6w | 5w | 5w", oct=5, dyn='pp', hp=[('<', 0, 1, 'p'), ('>', 1, 4, 'ppp')])
    e2.chords(['vn2', 'va'], n=2, dyn='ppp')
    e2.bass(['vc', 'cb'], dyn='ppp')
    e2.chords(['hn1', 'hn3'], n=2, dyn='ppp', b=(0, 2))
    e2.mel([("eh", 0)], "rw | rw | 3h 5,h | 1w", oct=4, dyn='pp', expr='wie ein Abschied')
    f = S.section(6, "I | I | I | I | I | I")
    f.gtext(0, 'Ersterbend', weight=None, style='italic')
    f.mel([('vn1', 0)], "5h 6s 5s 4s 5s 1'q | 1'w | 1'w | 3'w | 3'w | 3'w@", oct=5, dyn='pp', hp=('>', 'pppp'))
    f.text(['vn1', 'vn2', 'va'], 0, 'senza sord.')
    f.chords(['vn2', 'va'], n=2, dyn='ppp', hp=('>', 'pppp'), ferm_last=True)
    f.bass(['vc', 'cb'], dyn='ppp', hp=('>', 'pppp'), ferm_last=True)
    f.chords(['hn3'], n=2, b=(2, 6), dyn='ppp', hp=('>', 'pppp'), ferm_last=True)
    f.mel([('cel', 0)], "rw | 1'h 5h | 3h 1h | rw | rw | rw", oct=5, dyn='pp')
    f.mel([('glock', 0)], "rw | rw | rw | 1'w | rw | rw", oct=6, dyn='ppp')
    f.bass('hp', rhythm='w', b=(3, 4), dyn='pp')
    rit(f, 2, 6, 40, 30, 'morendo')
    S.measures[-1].barline = 'light-heavy'
