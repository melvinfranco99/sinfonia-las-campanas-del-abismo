"""Motor de composición y escritura MusicXML para la sinfonía.

Representación de alturas: (dia, midi) donde dia = 7*octava + letra (C=0..B=6).
Así se conserva la ortografía correcta (Fa# vs Solb) también al transportar.
"""
import re, itertools, bisect as _bisect
from collections import Counter
from xml.sax.saxutils import escape

DIV = 24  # divisiones por negra
LET = 'CDEFGAB'
NAT = [0, 2, 4, 5, 7, 9, 11]
MAJ = [0, 2, 4, 5, 7, 9, 11]
MIN = [0, 2, 3, 5, 7, 8, 10]
DYN = ['pppp', 'ppp', 'pp', 'p', 'mp', 'mf', 'f', 'ff', 'fff', 'ffff']


def dsh(d, k):
    i = DYN.index(d) + k
    return DYN[max(0, min(len(DYN) - 1, i))]


def p_from(m, letter):
    alter = ((m - NAT[letter]) + 6) % 12 - 6
    octv = (m - alter - NAT[letter]) // 12 - 1
    return (7 * octv + letter, m)


def pname(s):
    mm = re.match(r'([A-G])([#b]*)(-?\d)$', s)
    L = LET.index(mm[1]); a = mm[2].count('#') - mm[2].count('b'); o = int(mm[3])
    return (7 * o + L, 12 * (o + 1) + NAT[L] + a)


def spell(p):
    dia, midi = p
    L = dia % 7; o = dia // 7
    return LET[L], midi - (12 * (o + 1) + NAT[L]), o



def add_child(x, child):
    """Inserta offset/staff en <direction> respetando el orden MusicXML (antes de <sound>)."""
    i = x.find('<sound')
    if i < 0:
        i = x.rfind('</direction>')
    return x[:i] + child + x[i:]

# ----------------------------------------------------------------- tonalidad
class Key:
    def __init__(self, name, mode='major'):
        self.name = name
        self.letter = LET.index(name[0])
        self.acc = name[1:].count('#') - name[1:].count('b')
        self.pc = (NAT[self.letter] + self.acc) % 12
        self.mode = mode
        self.scale = MAJ if mode == 'major' else MIN

    def fifths(self):
        base = {'F': -1, 'C': 0, 'G': 1, 'D': 2, 'A': 3, 'E': 4, 'B': 5}[LET[self.letter]] + 7 * self.acc
        return base if self.mode == 'major' else base - 3

    def deg(self, d, alter=0, octave=4):
        i = d - 1
        dia = octave * 7 + self.letter + i
        midi = 12 * (octave + 1) + NAT[self.letter] + self.acc + self.scale[i % 7] + 12 * (i // 7) + alter
        return (dia, midi)

    def tone(self, d, alter=0):
        """(letra, pc) del grado d."""
        return ((self.letter + d - 1) % 7, (self.pc + self.scale[(d - 1) % 7] + alter) % 12)

    def scale_tones(self, raised7=False):
        out = []
        for d in range(1, 8):
            a = 1 if (raised7 and self.mode == 'minor' and d in (6, 7)) else 0
            out.append(self.tone(d, a))
        return out

    def __repr__(self):
        return f'{self.name} {self.mode}'


# ----------------------------------------------------------------- acordes
IV = dict(R=(0, 0), M3=(2, 4), m3=(2, 3), P5=(4, 7), d5=(4, 6), A5=(4, 8), m7=(6, 10), M7=(6, 11),
          d7=(6, 9), M9=(1, 2), m9=(1, 1), P4=(3, 5), M6=(5, 9), A6=(5, 10), A4=(3, 6))
ROM = {'i': 1, 'ii': 2, 'iii': 3, 'iv': 4, 'v': 5, 'vi': 6, 'vii': 7}
RX = re.compile(r'^([b#]?)(Ger|Fr|It|N|Cad|VII|VI|IV|V|III|II|I|vii|vi|iv|v|iii|ii|i)'
                r'(maj7|o7|h7|b9|sus4|add6|o|\+|7|9|6)?(?::(\d))?$')


class Chord:
    def __init__(self, tones, bass_idx=0, roles=None, name=''):
        self.tones = tones  # [(letra, pc)] en orden raíz,3ª,5ª,7ª,9ª
        self.roles = roles or ['R', '3', '5', '7', '9'][:len(tones)]
        self.bass_idx = bass_idx
        self.name = name
        self.pcmap = {pc: L for (L, pc) in tones}
        self.sig = (tuple(tones), bass_idx)

    def pitch(self, m):
        return p_from(m, self.pcmap[m % 12])

    def bass_tone(self):
        return self.tones[self.bass_idx]

    def role_of(self, pc):
        for (L, p), r in zip(self.tones, self.roles):
            if p == pc:
                return r
        return None


def parse_chord(s, key):
    s = s.strip()
    if s.startswith('['):  # acorde absoluto [Ab,C,Eb] (primero = bajo)
        names = s[1:-1].split(',')
        tones = []
        for n in names:
            L = LET.index(n[0]); a = n[1:].count('#') - n[1:].count('b')
            tones.append((L, (NAT[L] + a) % 12))
        return Chord(tones, 0, ['R'] + ['x'] * (len(tones) - 1), s)
    if '/' in s:
        left, right = s.split('/', 1)
        tgt = parse_chord(right, key)
        L, pc = tgt.tones[0]
        acc = ((pc - NAT[L]) + 6) % 12 - 6
        name = LET[L] + ('#' * acc if acc > 0 else 'b' * (-acc))
        mode = 'major' if (tgt.tones[1][1] - pc) % 12 == 4 else 'minor'
        c = parse_chord(left, Key(name, mode)); c.name = s
        return c
    m = RX.match(s)
    if not m:
        raise ValueError('acorde inválido: ' + s)
    acc, num, q, inv = m.groups()
    a = {'b': -1, '#': 1, '': 0, None: 0}[acc]
    t = key.tone
    if num == 'N':
        rL, rpc = (key.letter + 1) % 7, (key.pc + 1) % 12
        ivs = [IV['R'], IV['M3'], IV['P5']]; roles = ['R', '3', '5']; bass = 1
    elif num in ('Ger', 'Fr', 'It'):
        rL, rpc = (key.letter + 5) % 7, (key.pc + 8) % 12
        ivs = {'Ger': [IV['R'], IV['M3'], IV['P5'], IV['A6']],
               'Fr': [IV['R'], IV['M3'], IV['A4'], IV['A6']],
               'It': [IV['R'], IV['M3'], IV['A6']]}[num]
        roles = ['R', '3', '5', '7'][:len(ivs)]; bass = 0
    else:
        if num == 'Cad':
            num = 'I' if key.mode == 'major' else 'i'; inv = inv or '5'
        d = ROM[num.lower()]
        rL, rpc = t(d, a)
        if key.mode == 'minor' and num == 'vii' and q in ('o', 'o7', 'h7'):
            rpc = (rpc + 1) % 12
        up = num.isupper()
        third = IV['M3'] if up else IV['m3']
        ivs = [IV['R'], third, IV['P5']]
        if q == 'o': ivs = [IV['R'], IV['m3'], IV['d5']]
        elif q == '+': ivs = [IV['R'], IV['M3'], IV['A5']]
        elif q == 'o7': ivs = [IV['R'], IV['m3'], IV['d5'], IV['d7']]
        elif q == 'h7': ivs = [IV['R'], IV['m3'], IV['d5'], IV['m7']]
        elif q == '7': ivs = ivs + [IV['m7']]
        elif q == 'maj7': ivs = ivs + [IV['M7']]
        elif q == '9': ivs = ivs + [IV['m7'], IV['M9']]
        elif q == 'b9': ivs = ivs + [IV['m7'], IV['m9']]
        elif q == 'sus4': ivs = [IV['R'], IV['P4'], IV['P5']]
        elif q in ('6', 'add6'): ivs = ivs + [IV['M6']]
        roles = ['R', '3', '5', '7', '9'][:len(ivs)]
        if q == 'sus4': roles = ['R', '4', '5']
        if q in ('6', 'add6'): roles = ['R', '3', '5', '6']
        bass = 0
        if inv:
            want = {'3': 2, '5': 4, '7': 6}[inv]
            bass = [i for i, iv in enumerate(ivs) if iv[0] == want][0]
    tones = [((rL + dd) % 7, (rpc + ss) % 12) for dd, ss in ivs]
    return Chord(tones, bass, roles, s)


ROLE_W = {'R': 3.0, '3': 4.0, '5': 0.8, '7': 3.5, '9': 1.5, '4': 3.0, '6': 2.0, 'x': 2.5}
DBL_P = {'R': 0.2, '3': 2.5, '5': 0.5, '7': 6.0, '9': 4.0, '4': 4.0, '6': 3.0, 'x': 3.0}
_vcache = {}


def voice(chord, n, lo, hi, prev=None):
    """Elige n alturas del acorde en [lo,hi] con buena conducción de voces."""
    k = (chord.sig, n, lo, hi, prev)
    if k in _vcache:
        return _vcache[k]
    c = [m for m in range(lo, hi + 1) if m % 12 in chord.pcmap]
    if not c:
        _vcache[k] = []
        return []
    n = min(n, len(c))
    best, bs = None, 1e9
    for combo in itertools.combinations(c, n):
        s = 0.0
        cnt = Counter(m % 12 for m in combo)
        if n >= 2:
            f = 1.0 if n >= 3 else 0.6
            for (L, pc), r in zip(chord.tones, chord.roles):
                if pc not in cnt:
                    s += ROLE_W[r] * f
        for pc, kk in cnt.items():
            if kk > 1:
                s += (kk - 1) * DBL_P.get(chord.role_of(pc), 3)
        for a, b in zip(combo, combo[1:]):
            g = b - a
            if g < 3: s += 5
            if g > 12: s += (g - 12) * 0.5
            if a < 52 and g < 7: s += (7 - g) * 0.9
        if prev and len(prev) == n:
            s += sum(abs(x - y) for x, y in zip(combo, prev)) * 0.45
        else:
            s += abs(sum(combo) / n - (lo + hi) / 2) * 0.35
        if s < bs:
            bs, best = s, combo
    res = tuple(best)
    _vcache[k] = res
    return res


# ----------------------------------------------------------------- parsers
DUR = {'w': 96, 'h': 48, 'q': 24, 'e': 12, 's': 6, 'x': 3, 't': 8, 'T': 16}
MEL_RX = re.compile(r"^(\()?([#bn]*)(\d|r)([',]*)([whqesxtT])(\.*)([*>_^~@!%]*)(\))?$")


def _dur(letter, dots):
    d = DUR[letter]
    if dots == 1: d = d * 3 // 2
    if dots == 2: d = d * 7 // 4
    return d


def parse_mel(text, key, octave):
    """Devuelve lista de dicts: dur, p (None=silencio), arts, ss, se, tup, trem."""
    out = []
    tie = False
    tcount = {}
    for tok in text.replace('|', ' ').split():
        m = MEL_RX.match(tok)
        if not m:
            raise ValueError('token melódico inválido: ' + tok)
        sl, acc, dg, om, L, dots, arts, sr = m.groups()
        d = _dur(L, len(dots))
        if dg == 'r':
            p = None
        else:
            a = acc.count('#') - acc.count('b')
            p = key.deg(int(dg), a, octave + om.count("'") - om.count(','))
        if tie and out and p is not None and out[-1]['p'] == p:
            out[-1]['dur'] += d
            if sr: out[-1]['se'] = True
            out[-1]['arts'] |= set(arts) - {'~'}
            tie = '~' in arts
            continue
        ev = dict(dur=d, p=p, arts=set(arts) - {'~'}, ss=bool(sl), se=bool(sr), tup=None, trem=0)
        if L in 'tT':
            c = tcount.get(L, 0)
            ev['tup'] = 'start' if c % 3 == 0 else ('stop' if c % 3 == 2 else 'mid')
            tcount[L] = c + 1
        else:
            tcount = {}
        if '%' in arts:
            ev['trem'] = 3
        out.append(ev)
        tie = '~' in arts
    return out


PAT_RX = re.compile(r"^(-)?([whqesxtT])(\.*)([*>_^@!%]*)$")


def parse_pat(text):
    out = []
    tc = 0
    for tok in text.split():
        m = PAT_RX.match(tok)
        if not m:
            raise ValueError('patrón inválido: ' + tok)
        rest, L, dots, arts = m.groups()
        d = _dur(L, len(dots))
        tup = None
        if L in 'tT':
            tup = 'start' if tc % 3 == 0 else ('stop' if tc % 3 == 2 else 'mid'); tc += 1
        else:
            tc = 0
        out.append(dict(dur=d, rest=bool(rest), arts=set(arts), tup=tup, trem=3 if '%' in arts else 0))
    return out


# ----------------------------------------------------------------- partitura
class Ev:
    __slots__ = ('start', 'dur', 'pitches', 'staff', 'arts', 'trem', 'ss', 'se', 'tup', 'gliss', 'xst')

    def __init__(self, start, dur, pitches, staff=1, arts=(), trem=0, ss=False, se=False, tup=None):
        self.start, self.dur, self.pitches, self.staff = start, dur, list(pitches), staff
        self.arts, self.trem, self.ss, self.se, self.tup = set(arts), trem, ss, se, tup
        self.gliss = None
        self.xst = False

    @property
    def end(self):
        return self.start + self.dur


class Part:
    def __init__(self, pid, name, abbr, prog, sound, clef='G', lo=0, hi=127, tr=(0, 0),
                 staves=1, unp=None, pad=None, bass=None, iname=None):
        self.pid, self.name, self.abbr, self.prog, self.sound = pid, name, abbr, prog, sound
        self.clef, self.lo, self.hi, self.tr, self.staves, self.unp = clef, lo, hi, tr, staves, unp
        self.pad = pad or (lo + 5, hi - 7)
        self.bass = bass or (lo, lo + 19)
        self.iname = iname or name
        self.events = []
        self.dirs = []  # (pos, staff, xml, atend, prio)
        self.prev = {}
        self.lastbass = None

    def add(self, ev):
        if ev.pitches and ev.dur > 0:
            self.events.append(ev)

    def dir(self, pos, xml, staff=1, atend=False, prio=5):
        self.dirs.append((pos, staff, xml, atend, prio))


class Measure:
    def __init__(self, start, ts, key):
        self.start, self.ts, self.key = start, ts, key
        self.length = DIV * 4 * ts[0] // ts[1]
        self.gdirs = []  # (pos, xml)
        self.barline = None
        self.rest_fermata = False
        self.new_key = self.new_ts = False
        self.page_break = False
        self.sys_break = False


def dyn_xml(d, placement='below'):
    return (f'<direction placement="{placement}"><direction-type><dynamics><{d}/></dynamics>'
            f'</direction-type></direction>')


def words_xml(t, placement='above', style='italic', weight=None, size=None):
    at = f' font-style="{style}"' if style else ''
    if weight: at += f' font-weight="{weight}"'
    if size: at += f' font-size="{size}"'
    return (f'<direction placement="{placement}"><direction-type><words{at}>{escape(t)}</words>'
            f'</direction-type></direction>')


def wedge_xml(kind):
    t = {'<': 'crescendo', '>': 'diminuendo', 'stop': 'stop'}[kind]
    return f'<direction placement="below"><direction-type><wedge type="{t}" number="1"/></direction-type></direction>'


class Score:
    def __init__(self, title, composer):
        self.title, self.composer = title, composer
        self.parts = {}
        self.order = []
        self.measures = []
        self.pos = 0
        self.ts = (4, 4)
        self.key = Key('C')
        self.bpm = 100

    def add_part(self, part):
        self.parts[part.pid] = part
        self.order.append(part.pid)

    # --------------------------------------------- estructura
    def meter(self, n, d):
        self.ts = (n, d)

    def set_key(self, name, mode='major'):
        self.key = Key(name, mode)

    def gdir(self, pos, xml):
        m = self.measure_at(pos)
        m.gdirs.append((pos, xml))

    def measure_at(self, pos):
        lo, hi = 0, len(self.measures) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.measures[mid].start <= pos:
                lo = mid
            else:
                hi = mid - 1
        return self.measures[lo]

    def tempo(self, bpm, text=None, unit='quarter', dot=False, shown=None, pos=None):
        pos = self.pos if pos is None else pos
        self.bpm = bpm
        shown = shown or bpm
        dt = '<direction-type><words font-weight="bold" font-size="12">%s</words></direction-type>' % escape(text) if text else ''
        mt = (f'<direction-type><metronome parentheses="no"><beat-unit>{unit}</beat-unit>'
              f'{"<beat-unit-dot/>" if dot else ""}<per-minute>{shown}</per-minute></metronome></direction-type>')
        self._pending_tempo = (pos, f'<direction placement="above">{dt}{mt}<sound tempo="{bpm}"/></direction>')

    def silent_tempo(self, pos, bpm):
        self.gdir(pos, f'<direction placement="above"><direction-type><words print-object="no"> </words>'
                       f'</direction-type><sound tempo="{bpm:.1f}"/></direction>')

    def section(self, nbars, chords=None, **kw):
        return Section(self, nbars, chords, **kw)

    # --------------------------------------------- escritura
    def restate_dynamics(self, gap_bars=2):
        """Re-escribe la dinámica vigente en cada entrada tras un silencio largo (práctica editorial)."""
        import re as _re
        starts = [m.start for m in self.measures]
        mv_starts = [m.start for m in self.measures if m.page_break] + [0]
        added = 0
        for P in self.parts.values():
            dyns = sorted((d[0], _re.search(r'<dynamics><(\w+)/>', d[2]).group(1))
                          for d in P.dirs if '<dynamics>' in d[2])
            evs = sorted([e for e in P.events if e.staff == 1 or P.staves == 1], key=lambda e: e.start)
            prev_end = None
            for e in evs:
                mvs = max([x for x in mv_starts if x <= e.start])
                new_mv = prev_end is None or prev_end <= mvs
                long_gap = prev_end is not None and e.start - prev_end >= gap_bars * self.measure_at(e.start).length
                if new_mv or long_gap:
                    cur = [d for d in dyns if d[0] <= e.start]
                    has = any(d[0] == e.start for d in dyns)
                    if cur and not has:
                        P.dir(e.start, dyn_xml(cur[-1][1]), prio=1)
                        added += 1
                prev_end = e.end if prev_end is None else max(prev_end, e.end)
        return added

    def write(self, path):
        W = []
        w = W.append
        w('<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n')
        w('<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
          '"http://www.musicxml.org/dtds/partwise.dtd">\n<score-partwise version="4.0">\n')
        w(f'<work><work-title>{escape(self.title)}</work-title></work>\n')
        w(f'<identification><creator type="composer">{escape(self.composer)}</creator>'
          '<encoding><software>sinfonia-gen</software></encoding></identification>\n')
        w('<defaults><scaling><millimeters>6.5</millimeters><tenths>40</tenths></scaling>'
          '<page-layout><page-height>1828</page-height><page-width>1292</page-width></page-layout></defaults>\n')
        w(f'<credit page="1"><credit-type>title</credit-type><credit-words justify="center" valign="top" '
          f'font-size="28" default-x="646" default-y="1500">{escape(self.title)}</credit-words></credit>\n')
        for i, (txt, size, kind) in enumerate(getattr(self, 'cover', [])):
            w(f'<credit page="1"><credit-type>{kind}</credit-type><credit-words justify="center" valign="top" '
              f'font-size="{size}" default-x="646" default-y="{1420 - 60 * i}">{escape(txt)}</credit-words></credit>\n')
        w(f'<credit page="1"><credit-type>composer</credit-type><credit-words justify="right" valign="top" '
          f'font-size="12" default-x="1220" default-y="1300">{escape(self.composer)}</credit-words></credit>\n')
        w('<part-list>\n')
        groups = getattr(self, 'groups', [])
        for i, pid in enumerate(self.order):
            for g in groups:
                if g[1] == pid:
                    w(f'<part-group type="start" number="{g[0]}"><group-symbol>{g[3]}</group-symbol>'
                      f'<group-barline>yes</group-barline></part-group>\n')
            P = self.parts[pid]
            w(f'<score-part id="{pid}"><part-name>{escape(P.name)}</part-name>'
              f'<part-abbreviation>{escape(P.abbr)}</part-abbreviation>')
            w(f'<score-instrument id="{pid}-I1"><instrument-name>{escape(P.iname)}</instrument-name>'
              f'<instrument-sound>{P.sound}</instrument-sound></score-instrument>')
            ch = 10 if P.unp else (i % 15) + 1 if (i % 15) + 1 < 10 else (i % 15) + 2
            w(f'<midi-instrument id="{pid}-I1"><midi-channel>{ch}</midi-channel>')
            if P.unp:
                w(f'<midi-unpitched>{P.unp + 1}</midi-unpitched>')
            else:
                w(f'<midi-program>{P.prog + 1}</midi-program>')
            w('<volume>80</volume></midi-instrument></score-part>\n')
            for g in groups:
                if g[2] == pid:
                    w(f'<part-group type="stop" number="{g[0]}"/>\n')
        w('</part-list>\n')
        for pid in self.order:
            self._write_part(self.parts[pid], w, first=(pid == self.order[0]))
        w('</score-partwise>\n')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(''.join(W))

    def _clean(self, P):
        byst = {}
        if P.staves > 1:
            evs = []
            for e in P.events:
                if e.xst:
                    e.staff = 1
                    evs.append(e)
                    continue
                hi = [p for p in e.pitches if p[1] >= 60]
                lo = [p for p in e.pitches if p[1] < 60]
                if hi and lo:
                    e2 = Ev(e.start, e.dur, lo, 2, e.arts, e.trem, e.ss, e.se, e.tup)
                    e.pitches = hi; e.staff = 1
                    evs += [e, e2]
                else:
                    e.staff = 1 if hi else 2
                    evs.append(e)
            P.events = evs
        for e in sorted(P.events, key=lambda e: (e.staff, e.start, -e.dur)):
            L = byst.setdefault(e.staff, [])
            if L and e.start < L[-1].end:
                prev = L[-1]
                if e.start == prev.start:
                    for p in e.pitches:
                        if p not in prev.pitches:
                            prev.pitches.append(p)
                    prev.arts |= e.arts
                    continue
                if prev.tup:  # no truncar tresillos: descartar el nuevo solapado
                    continue
                prev.dur = e.start - prev.start
            L.append(e)
        for L in byst.values():
            for e in L:
                e.pitches = sorted(set(e.pitches), key=lambda p: p[1])
        return byst

    def _write_part(self, P, w, first):
        byst = self._clean(P)
        # índice de eventos por compás
        segs = {}
        for st, L in byst.items():
            for e in L:
                s, end = e.start, e.end
                k = 0
                while s < end:
                    m = self.measure_at(s)
                    me = m.start + m.length
                    se = min(end, me)
                    segs.setdefault((st, m.start), []).append((s, se - s, e, s == e.start, se == end))
                    s = se
        dirs = {}
        for d in P.dirs:
            pos = d[0]
            m = self.measure_at(pos - 1 if d[3] else pos)
            dirs.setdefault((d[1], m.start), []).append(d)
        tr_d, tr_s = P.tr
        import bisect as _bs
        xs = sorted((e.start, e.end) for e in P.events if e.xst and any(p[1] < 60 for p in e.pitches))
        self._xs = (xs, [a for a, b in xs])
        w(f'<part id="{P.pid}">\n')
        prev_key = prev_ts = None
        for mi, m in enumerate(self.measures):
            w(f'<measure number="{mi + 1}">')
            if m.page_break:
                w('<print new-page="yes"/>')
            elif m.sys_break:
                w('<print new-system="yes"/>')
            attrs = ''
            kf = m.key.fifths()
            if not P.unp:
                wk = kf + ((tr_s * 7) % 12 + 6) % 12 - 6 if tr_s % 12 else kf
                if (tr_s * 7) % 12 == 6:
                    wk = kf + 6
                while wk > 7: wk -= 12
                while wk < -7: wk += 12
            else:
                wk = 0
            if mi == 0:
                attrs += f'<divisions>{DIV}</divisions>'
            if (wk, m.key.mode) != prev_key:
                if prev_key is not None and prev_key[0] != wk and not P.unp:
                    pass
                attrs += f'<key><fifths>{wk}</fifths><mode>{m.key.mode}</mode></key>'
                prev_key = (wk, m.key.mode)
            if m.ts != prev_ts:
                attrs += f'<time><beats>{m.ts[0]}</beats><beat-type>{m.ts[1]}</beat-type></time>'
                prev_ts = m.ts
            if mi == 0:
                if P.staves > 1:
                    attrs += f'<staves>{P.staves}</staves>'
                if P.unp:
                    attrs += '<clef><sign>percussion</sign></clef><staff-details><staff-lines>1</staff-lines></staff-details>'
                elif P.staves > 1:
                    attrs += '<clef number="1"><sign>G</sign><line>2</line></clef><clef number="2"><sign>F</sign><line>4</line></clef>'
                else:
                    c = {'G': ('G', 2), 'F': ('F', 4), 'C': ('C', 3), 'T': ('C', 4)}[P.clef]
                    attrs += f'<clef><sign>{c[0]}</sign><line>{c[1]}</line></clef>'
                if tr_s and not P.unp:
                    tot = -tr_s
                    octs = int(tot / 12)
                    rem = tot - 12 * octs
                    dia = -tr_d - 7 * octs
                    attrs += (f'<transpose><diatonic>{dia}</diatonic><chromatic>{rem}</chromatic>'
                              + (f'<octave-change>{octs}</octave-change>' if octs else '') + '</transpose>')
            if attrs:
                w(f'<attributes>{attrs}</attributes>')
            if first:
                for pos, x in sorted(m.gdirs, key=lambda t: t[0]):
                    off = pos - m.start
                    if off:
                        x = add_child(x, f'<offset sound="yes">{off}</offset>')
                    w(x)
            for st in range(1, P.staves + 1):
                if st > 1:
                    w(f'<backup><duration>{m.length}</duration></backup>')
                self._write_staff(P, m, st, segs.get((st, m.start), []), dirs.get((st, m.start), []), w)
            if m.barline:
                w(f'<barline location="right"><bar-style>{m.barline}</bar-style></barline>')
            w('</measure>\n')
        w('</part>\n')

    def _write_staff(self, P, m, st, segs, dirs, w):
        voice = 1 if st == 1 else 5
        segs.sort(key=lambda t: t[0])
        dirs = sorted(dirs, key=lambda d: (d[0], d[4]))
        items = []
        cur = m.start
        mend = m.start + m.length
        for s, d, e, isfirst, islast in segs:
            if s > cur:
                items.append(('r', cur, s - cur, None, False, False))
                cur = s
            if s < cur:
                continue
            items.append(('n', s, d, e, isfirst, islast))
            cur = s + d
        if cur < mend:
            items.append(('r', cur, mend - cur, None, False, False))
        di = 0
        used = set()

        def emit_dirs(t0, t1):
            for k, dd in enumerate(dirs):
                if k in used or dd[3]:
                    continue
                if t0 <= dd[0] < t1 or (dd[0] < t0 and t0 == m.start):
                    off = dd[0] - t0 if dd[0] >= t0 else 0
                    x = dd[2]
                    if off:
                        x = add_child(x, f'<offset sound="yes">{off}</offset>')
                    if st > 1:
                        x = add_child(x, f'<staff>{st}</staff>')
                    w(x)
                    used.add(k)

        full_rest = len(items) == 1 and items[0][0] == 'r'
        for it in items:
            kind, s, d, e, isfirst, islast = it
            emit_dirs(s, s + d)
            if kind == 'r':
                hide = False
                if st > 1 and self._xs[0]:
                    xs, xa = self._xs
                    i = _bisect.bisect_left(xa, s + d)
                    hide = any(a < s + d and b > s for a, b in xs[max(0, i - 64):i])
                if hide:
                    w(f'<note print-object="no"><rest/><duration>{d}</duration><voice>{voice}</voice>'
                      f'<staff>{st}</staff></note>')
                    continue
                if full_rest:
                    ferm = '<notations><fermata type="upright"/></notations>' if m.rest_fermata else ''
                    w(f'<note><rest measure="yes"/><duration>{d}</duration><voice>{voice}</voice>'
                      + (f'<staff>{st}</staff>' if P.staves > 1 else '') + f'{ferm}</note>')
                else:
                    for (pp, dd) in self._decomp(s - m.start, d, m):
                        self._note(w, P, None, dd, voice, st, rest=True)
                continue
            pieces = self._decomp(s - m.start, d, m) if not e.tup else [(s - m.start, d)]
            for i, (pp, dd) in enumerate(pieces):
                tstart = not (isfirst and i == 0)
                tend = not (islast and i == len(pieces) - 1)
                self._note(w, P, e, dd, voice, st, tie_stop=tstart, tie_start=tend,
                           first=(isfirst and i == 0), last=(islast and i == len(pieces) - 1))
        for k, dd in enumerate(dirs):
            if k not in used:
                x = dd[2]
                if st > 1:
                    x = add_child(x, f'<staff>{st}</staff>')
                w(x)

    ALLOWED = [144, 96, 72, 48, 36, 24, 18, 12, 9, 6, 3]
    ALIGN = {144: 48, 96: 48, 72: 24, 48: 24, 36: 12, 24: 12, 18: 6, 12: 6, 9: 3, 6: 3, 3: 3}
    TYPES = {144: ('whole', 1), 96: ('whole', 0), 72: ('half', 1), 48: ('half', 0), 36: ('quarter', 1),
             24: ('quarter', 0), 18: ('eighth', 1), 12: ('eighth', 0), 9: ('16th', 1), 6: ('16th', 0),
             3: ('32nd', 0), 84: ('half', 2), 42: ('quarter', 2), 21: ('eighth', 2)}

    def _decomp(self, p, d, m):
        out = []
        compound = m.ts[1] == 8 and m.ts[0] % 3 == 0
        while d > 0:
            for v in self.ALLOWED:
                if v > d:
                    continue
                if v == 96 and m.length < 96:
                    continue
                al = self.ALIGN[v]
                if compound and v in (36, 72):
                    al = 36 if v == 36 else 36
                if p % al == 0 or v <= 3:
                    # en 4/4 evitar cruzar la mitad del compás con negras/blancas no alineadas
                    if m.ts == (4, 4) and v == 36 and p % 48 and (p % 48) + v > 48:
                        continue
                    out.append((p, v)); p += v; d -= v
                    break
            else:
                out.append((p, d)); p += d; d = 0  # no debería ocurrir
        return out

    def _note(self, w, P, e, d, voice, st, rest=False, tie_start=False, tie_stop=False, first=True, last=True):
        if e is not None and e.tup:
            typ = {8: 'eighth', 16: 'quarter', 4: '16th'}[e.dur]; dots = 0
        else:
            typ, dots = self.TYPES.get(d, ('quarter', 0))
        stx = f'<staff>{st}</staff>' if P.staves > 1 else ''
        if rest:
            w(f'<note><rest/><duration>{d}</duration><voice>{voice}</voice><type>{typ}</type>'
              + '<dot/>' * dots + f'{stx}</note>')
            return
        pitches = e.pitches if not P.unp else [None]
        for ci, p in enumerate(pitches):
            x = ['<note>']
            if ci:
                x.append('<chord/>')
            if P.unp:
                x.append('<unpitched><display-step>E</display-step><display-octave>4</display-octave></unpitched>')
            else:
                wp = (p[0] + P.tr[0], p[1] + P.tr[1])
                step, alt, octv = spell(wp)
                if abs(alt) == 2 and P.pid in ('hp', 'timp', 'cel', 'glock', 'xyl', 'bells', 'org'):
                    wp = (wp[0] + (1 if alt > 0 else -1), wp[1])
                    step, alt, octv = spell(wp)
                x.append(f'<pitch><step>{step}</step>' + (f'<alter>{alt}</alter>' if alt else '')
                         + f'<octave>{octv}</octave></pitch>')
            x.append(f'<duration>{d}</duration>')
            if tie_stop: x.append('<tie type="stop"/>')
            if tie_start: x.append('<tie type="start"/>')
            if P.unp:
                x.append(f'<instrument id="{P.pid}-I1"/>')
            x.append(f'<voice>{voice}</voice><type>{typ}</type>' + '<dot/>' * dots)
            if e.tup:
                n = '<normal-type>eighth</normal-type>' if e.dur == 8 else ''
                x.append('<time-modification><actual-notes>3</actual-notes><normal-notes>2</normal-notes></time-modification>')
            if P.staves > 1 and e.xst and p is not None and p[1] < 60:
                x.append('<staff>2</staff>')
            else:
                x.append(stx)
            nt = []
            if tie_stop: nt.append('<tied type="stop"/>')
            if tie_start: nt.append('<tied type="start"/>')
            if ci == 0:
                if e.ss and first: nt.append('<slur type="start" number="1"/>')
                if e.se and last: nt.append('<slur type="stop" number="1"/>')
                if e.tup in ('start', 'stop'):
                    nt.append(f'<tuplet type="{e.tup}"/>')
            arts = []
            if first:
                if '*' in e.arts: arts.append('<staccato/>')
                if '>' in e.arts: arts.append('<accent/>')
                if '_' in e.arts: arts.append('<tenuto/>')
                if '^' in e.arts: arts.append('<strong-accent type="up"/>')
                if '!' in e.arts: arts.append('<staccatissimo/>')
            if arts and ci == 0:
                nt.append('<articulations>' + ''.join(arts) + '</articulations>')
            if e.trem:
                nt.append(f'<ornaments><tremolo type="single">{e.trem}</tremolo></ornaments>')
            if '@' in e.arts and last and ci == 0:
                nt.append('<fermata type="upright"/>')
            if nt:
                x.append('<notations>' + ''.join(nt) + '</notations>')
            x.append('</note>')
            w(''.join(x))


# ----------------------------------------------------------------- secciones
class Section:
    def __init__(self, S, nbars, chords=None, ts=None, key=None, pedal=None):
        self.S = S
        if ts: S.ts = ts
        if key: S.key = key if isinstance(key, Key) else Key(*key)
        self.key = S.key
        self.ts = S.ts
        self.start = S.pos
        self.bars = []
        prev_m = S.measures[-1] if S.measures else None
        for i in range(nbars):
            m = Measure(S.pos, S.ts, S.key)
            if i == 0 and prev_m is not None:
                if prev_m.key.fifths() != m.key.fifths() or prev_m.key.mode != m.key.mode:
                    m.new_key = True
                    if not prev_m.barline:
                        prev_m.barline = 'light-light'
            S.measures.append(m)
            self.bars.append(m.start)
            S.pos += m.length
        self.end = S.pos
        self.blen = self.bars[1] - self.bars[0] if nbars > 1 else self.end - self.start
        pt = getattr(S, '_pending_tempo', None)
        if pt and pt[0] == self.start:
            S.gdir(pt[0], pt[1]); S._pending_tempo = None
        self.pedal = pedal  # (grado, alteración) para el bajo
        self.timeline = []
        if chords:
            self.set_chords(chords)

    def set_chords(self, chords):
        bars = [b for b in chords.split('|')]
        if len(bars) != len(self.bars):
            raise ValueError(f'{len(bars)} compases de acordes para sección de {len(self.bars)}: {chords[:60]}')
        tl = []
        prev = None
        for bi, b in enumerate(bars):
            toks = b.split()
            L = self.S.measure_at(self.bars[bi]).length
            n = len(toks)
            for ti, t in enumerate(toks):
                s = self.bars[bi] + L * ti // n
                e = self.bars[bi] + L * (ti + 1) // n
                if t == '.':
                    t = prev
                if tl and tl[-1][3] == t and tl[-1][1] == s:
                    tl[-1] = (tl[-1][0], e, tl[-1][2], t)
                else:
                    tl.append((s, e, parse_chord(t, self.key), t))
                prev = t
        self.timeline = tl
        if not hasattr(self.S, 'tl'):
            self.S.tl = []
        self.S.tl.extend(tl)

    def chord_at(self, pos):
        for s, e, c, n in self.timeline:
            if s <= pos < e:
                return c
        return self.timeline[-1][2]

    # ------------------------------------------ utilidades
    def rng(self, b):
        if b is None:
            return self.start, self.end
        if isinstance(b, int):
            return self.bars[b], self.end
        b0, b1 = b
        return self.bars[b0], (self.bars[b1] if b1 < len(self.bars) else self.end)

    def P(self, pid):
        return self.S.parts[pid]

    def dyn(self, pids, pos_or_bar, d, beat=0):
        pos = self.bars[pos_or_bar] + beat * DIV if isinstance(pos_or_bar, int) and pos_or_bar < len(self.bars) and pos_or_bar >= 0 else pos_or_bar
        for pid in _ids(pids):
            P = self.P(pid)
            P.dirs = [x for x in P.dirs if not (x[0] == pos and x[2].startswith('<direction placement="below"><direction-type><dynamics>'))]
            P.dir(pos, dyn_xml(d), prio=1)

    def hp(self, pids, b0, b1, kind, end=None, beat0=0, beat1=0):
        s = (self.bars[b0] if b0 < len(self.bars) else self.end) + beat0 * DIV
        e = (self.bars[b1] if b1 < len(self.bars) else self.end) + beat1 * DIV
        for pid in _ids(pids):
            P = self.P(pid)
            P.dir(s, wedge_xml(kind), prio=2)
            P.dir(e, wedge_xml('stop'), atend=True, prio=0)
        if end:
            self.dyn(pids, e, end)

    def text(self, pids, bar, t, beat=0, placement='above', style='italic', weight=None):
        pos = self.bars[bar] + int(beat * DIV)
        for pid in _ids(pids):
            self.P(pid).dir(pos, words_xml(t, placement, style, weight), prio=3)

    def gtext(self, bar, t, beat=0, weight='bold', style=None, size=None):
        pos = self.bars[bar] + int(beat * DIV)
        if weight == 'bold' and size is None and t != 'G.P.':
            # sección rotulada: letra de ensayo enmarcada + rótulo descriptivo
            S = self.S
            S.reh = getattr(S, 'reh', 0) + 1
            letter = 'ABCDEFGHJKLMNOPQRSTUVWXYZ'[S.reh - 1]
            S.gdir(pos, '<direction placement="above"><direction-type><rehearsal enclosure="square" '
                        f'font-weight="bold">{letter}</rehearsal></direction-type></direction>')
            if len(t) > 1:
                S.gdir(pos, words_xml(t, 'above', 'italic', None, None))
            return
        self.S.gdir(pos, words_xml(t, 'above', style, weight, size))

    def _apply_common(self, pids, s, e, dyn, hp):
        if dyn:
            self.dyn(pids, s, dyn)
        if hp:
            for h in (hp if isinstance(hp, list) else [hp]):
                if len(h) == 2:
                    kind, end = h; b0 = self.S.measures.index(self.S.measure_at(s)); b1i = None
                    self._hp_abs(pids, s, e, kind, end)
                else:
                    kind, b0, b1, end = h
                    self.hp(pids, b0, b1, kind, end)

    def _hp_abs(self, pids, s, e, kind, end):
        for pid in _ids(pids):
            P = self.P(pid)
            P.dir(s, wedge_xml(kind), prio=2)
            P.dir(e, wedge_xml('stop'), atend=True, prio=0)
        if end:
            self.dyn(pids, e, end)

    # ------------------------------------------ capas
    def mel(self, targets, text, oct=4, b=0, dyn=None, hp=None, slur='auto', arts='', key=None,
            expr=None, slur_len=None, trem=0, fit=True):
        key = key or self.key
        notes = parse_mel(text, key, oct)
        s0 = self.bars[b] if isinstance(b, int) else self.bars[b[0]] + int(b[1] * DIV)
        if '|' in text and (isinstance(b, int)):
            segs = text.split('|')
            for k, sg in enumerate(segs):
                bi = b + k
                if bi >= len(self.bars):
                    raise ValueError(f'melodía más larga que la sección: {text[:60]}')
                L = self.S.measure_at(self.bars[bi]).length
                tot = sum(n['dur'] for n in parse_mel(sg, key, oct)) if sg.strip() else 0
                if tot != L and not (k == len(segs) - 1 and tot < L):
                    raise ValueError(f'compás {k + 1} dura {tot / DIV} negras (esperado {L / DIV}): {sg.strip()}  <- {text[:50]}')
        total = sum(n['dur'] for n in notes)
        if s0 + total > self.end:
            raise ValueError(f'melodía excede la sección ({total / DIV} negras): {text[:50]}')
        explicit = any(n['ss'] for n in notes)
        if slur == 'auto' and not explicit:
            self._auto_slur(notes, s0, slur_len or 2 * self.blen)
        pids = []
        for t in targets:
            pid, sh, dbl = (t, 0, False) if isinstance(t, str) else (t[0], t[1], len(t) > 2)
            pids.append(pid)
            P = self.P(pid)
            shift = sh
            if fit:
                ps = [n['p'][1] for n in notes if n['p']]
                if ps:
                    lo_need = P.lo + (12 if dbl else 0)
                    for k in (0, -1, 1, -2, 2, -3, 3):
                        if min(ps) + 12 * (sh + k) >= lo_need and max(ps) + 12 * (sh + k) <= P.hi:
                            shift = sh + k
                            break
            pos = s0
            for n in notes:
                if n['p'] is not None:
                    p = (n['p'][0] + 7 * shift, n['p'][1] + 12 * shift)
                    while p[1] > P.hi: p = (p[0] - 7, p[1] - 12)
                    while p[1] < P.lo: p = (p[0] + 7, p[1] + 12)
                    ps_ = [p]
                    if dbl and p[1] - 12 >= P.lo:
                        ps_.append((p[0] - 7, p[1] - 12))
                    a = set(n['arts']) | set(arts)
                    P.add(Ev(pos, n['dur'], ps_, arts=a, trem=n['trem'] or trem, ss=n['ss'], se=n['se'], tup=n['tup']))
                pos += n['dur']
        if expr:
            for pid in pids:
                self.P(pid).dir(s0, words_xml(expr), prio=3)
        self._apply_common(pids, s0, s0 + total, dyn, hp)
        return s0 + total

    def _auto_slur(self, notes, s0, maxlen):
        pos = s0
        grp = []
        groups = []
        gstart = None
        for i, n in enumerate(notes):
            if n['p'] is None or '*' in n['arts'] or '!' in n['arts']:
                if len(grp) > 1: groups.append(grp)
                grp = []; gstart = None
            else:
                if gstart is None:
                    gstart = pos
                if pos - gstart >= maxlen and grp:
                    if len(grp) > 1: groups.append(grp)
                    grp = []; gstart = pos
                grp.append(i)
            pos += n['dur']
        if len(grp) > 1: groups.append(grp)
        for g in groups:
            notes[g[0]]['ss'] = True
            notes[g[-1]]['se'] = True

    def _attacks(self, s, e, rhythm):
        """Genera (pos, dur, arts, trem, tup) a partir de un patrón por compás o 'sus'."""
        out = []
        if rhythm == 'sus':
            for cs, ce, c, n in self.timeline:
                a, bnd = max(cs, s), min(ce, e)
                if a < bnd:
                    out.append((a, bnd - a, set(), 0, None))
            return out
        pats = rhythm if isinstance(rhythm, list) else [rhythm]
        bi = 0
        for bs in self.bars:
            if bs < s or bs >= e:
                continue
            pat = parse_pat(pats[bi % len(pats)])
            bi += 1
            pos = bs
            for t in pat:
                if not t['rest'] and pos < e:
                    out.append((pos, min(t['dur'], e - pos), t['arts'], t['trem'], t['tup']))
                pos += t['dur']
        return out

    def _split(self, att):
        """Parte cualquier nota que atraviese un cambio de acorde (la armonía manda)."""
        bounds = sorted({t[0] for t in self.timeline} | {t[1] for t in self.timeline})
        out = []
        for a in att:
            pos, d = a[0], a[1]
            if a[4]:
                out.append(a); continue
            cuts = [b for b in bounds if pos < b < pos + d]
            if not cuts:
                out.append(a); continue
            pts = [pos] + cuts + [pos + d]
            for i, (x, y) in enumerate(zip(pts, pts[1:])):
                out.append((x, y - x, a[2] if i == 0 else set(), a[3], None))
        return out

    def chords(self, targets, n=2, rng=None, rhythm='sus', b=None, dyn=None, hp=None, arts='',
               trem=0, expr=None, top_from=None, ferm_last=False, slur=False):
        s, e = self.rng(b)
        att = self._split(self._attacks(s, e, rhythm))
        pids = _ids(targets)
        for pid in pids:
            P = self.P(pid)
            lo, hi = rng if rng else P.pad
            prev = P.prev.get(('c', n))
            evs = []
            for (pos, d, a, tr, tup) in att:
                c = self.chord_at(pos)
                v = voice(c, n, lo, hi, prev)
                prev = v
                ps = [c.pitch(m) for m in v]
                ev = Ev(pos, d, ps, arts=set(a) | set(arts), trem=tr or trem, tup=tup)
                if rhythm == 'sus' and evs and evs[-1].pitches == ps and evs[-1].end == pos:
                    evs[-1].dur += d
                    continue
                evs.append(ev)
            if evs and ferm_last:
                evs[-1].arts.add('@')
            if slur and len(evs) > 1:
                evs[0].ss = True; evs[-1].se = True
            for ev in evs:
                P.add(ev)
            P.prev[('c', n)] = prev
        if expr:
            for pid in pids:
                self.P(pid).dir(s, words_xml(expr), prio=3)
        self._apply_common(pids, s, e, dyn, hp)

    def _bass_pitch(self, P, c, pos, tone, idx, rng):
        lo, hi = rng or P.bass
        if self.pedal and tone != 'root':
            L, pc = self.key.tone(*self.pedal) if isinstance(self.pedal, tuple) else self.key.tone(self.pedal)
        elif tone == 'root':
            L, pc = c.tones[0]
        elif tone == 'altbar' and (self.S.measures.index(self.S.measure_at(pos)) % 2 == 1) \
                and self.chord_at(pos - self.S.measure_at(pos).length) is c and len(c.tones) > 2 and c.roles[2] == '5':
            L, pc = c.tones[2]
        elif tone == 'alt' and idx % 2 == 1:
            L, pc = c.tones[2] if len(c.tones) > 2 else c.tones[0]
            if c.roles[2] not in ('5',):
                L, pc = c.tones[0]
        else:
            L, pc = c.bass_tone()
        cands = [m for m in range(lo, hi + 1) if m % 12 == pc]
        if not cands:
            cands = [m for m in range(lo - 12, hi + 13) if m % 12 == pc]
        ref = P.lastbass if P.lastbass is not None else (lo + hi) // 2 - 3
        m = min(cands, key=lambda x: (abs(x - ref), x))
        P.lastbass = m
        return p_from(m, L)

    def bass(self, targets, rhythm='sus', b=None, dyn=None, hp=None, arts='', tone='bass', dbl=False,
             rng=None, trem=0, expr=None, ferm_last=False):
        s, e = self.rng(b)
        att = self._attacks(s, e, rhythm)
        if not self.pedal or tone == 'root':
            att = self._split(att)
        pids = _ids(targets)
        for pid in pids:
            P = self.P(pid)
            evs = []
            lastbar = None
            idx = 0
            for (pos, d, a, tr, tup) in att:
                c = self.chord_at(pos)
                bar = self.S.measure_at(pos).start
                if bar != lastbar or (evs and self.chord_at(evs[-1].start) is not c):
                    idx = 0 if bar != lastbar else idx
                lastbar = bar
                p = self._bass_pitch(P, c, pos, tone, idx, rng)
                idx += 1
                ps = [p]
                if dbl and p[1] - 12 >= P.lo:
                    ps.append((p[0] - 7, p[1] - 12))
                if rhythm == 'sus' and evs and evs[-1].pitches == ps and evs[-1].end == pos:
                    evs[-1].dur += d
                    continue
                evs.append(Ev(pos, d, ps, arts=set(a) | set(arts), trem=tr or trem, tup=tup))
            if evs and ferm_last:
                evs[-1].arts.add('@')
            for ev in evs:
                P.add(ev)
        if expr:
            for pid in pids:
                self.P(pid).dir(s, words_xml(expr), prio=3)
        self._apply_common(pids, s, e, dyn, hp)

    def counter(self, targets, rng, rhythm='h', b=None, dyn=None, hp=None, expr=None, arts=''):
        """Línea de notas-guía (3ª/7ª preferidas), conducción por grado."""
        s, e = self.rng(b)
        att = self._split(self._attacks(s, e, rhythm))
        pids = _ids(targets)
        for pid in pids:
            P = self.P(pid)
            prev = P.prev.get('ctr')
            evs = []
            for (pos, d, a, tr, tup) in att:
                c = self.chord_at(pos)
                best, bs = None, 1e9
                for m in range(rng[0], rng[1] + 1):
                    if m % 12 not in c.pcmap: continue
                    r = c.role_of(m % 12)
                    sc = {'3': 0, '7': 0, '9': 1, 'R': 3, '5': 4}.get(r, 2)
                    if prev is not None:
                        mv = abs(m - prev)
                        sc += mv * 0.8 + (3 if mv == 0 else 0)
                    else:
                        sc += abs(m - sum(rng) / 2) * 0.3
                    if sc < bs: bs, best = sc, m
                if best is None: continue
                prev = best
                p = c.pitch(best)
                if rhythm == 'sus' and evs and evs[-1].pitches == [p] and evs[-1].end == pos:
                    evs[-1].dur += d; continue
                evs.append(Ev(pos, d, [p], arts=set(a) | set(arts)))
            # ligaduras de fraseo por cada 2 compases
            if len(evs) > 1:
                grp = []
                for ev in evs:
                    grp.append(ev)
                    if ev.end - grp[0].start >= 2 * self.blen:
                        if len(grp) > 1: grp[0].ss = True; grp[-1].se = True
                        grp = []
                if len(grp) > 1: grp[0].ss = True; grp[-1].se = True
            for ev in evs: P.add(ev)
            P.prev['ctr'] = prev
        if expr:
            for pid in pids: self.P(pid).dir(s, words_xml(expr), prio=3)
        self._apply_common(pids, s, e, dyn, hp)

    def arp(self, targets, rng, unit='s', b=None, dyn=None, hp=None, shape='up', staff=1, arts='',
            per=None):
        """Arpegios: notas del acorde en el registro rng, figura ascendente/ondulante."""
        s, e = self.rng(b)
        step = DUR[unit] if unit not in ('t',) else 8
        pids = _ids(targets)
        for pid in pids:
            P = self.P(pid)
            pos = s
            i = 0
            curc = None
            seq = []
            evs = []
            while pos < e:
                c = self.chord_at(pos)
                if c is not curc:
                    curc = c
                    ms = [m for m in range(rng[0], rng[1] + 1) if m % 12 in c.pcmap]
                    if shape == 'up':
                        seq = ms
                    elif shape == 'down':
                        seq = ms[::-1]
                    elif shape == 'wave':
                        seq = ms + ms[-2:0:-1]
                    else:
                        seq = ms
                    i = 0
                m = seq[i % len(seq)]
                tup = None
                if unit == 't':
                    k = ((pos - s) // 8) % 3
                    tup = ['start', 'mid', 'stop'][k]
                ev = Ev(pos, step, [c.pitch(m)], staff=staff, arts=set(arts), tup=tup)
                ev.xst = P.staves > 1
                evs.append(ev)
                i += 1
                pos += step
            # ligadura por pulso de blanca
            grp = []
            span = per or 2 * DIV
            for ev in evs:
                grp.append(ev)
                if ev.end - grp[0].start >= span:
                    grp[0].ss = True; grp[-1].se = True; grp = []
            if len(grp) > 1: grp[0].ss = True; grp[-1].se = True
            for ev in evs: P.add(ev)
        self._apply_common(pids, s, e, dyn, hp)

    def run(self, targets, bar, beat0, beats, lo, hi, unit='s', dyn=None, arts='', down=False):
        """Escala rápida (de lo a hi) sobre la tonalidad, en la posición indicada."""
        s = self.bars[bar] + int(beat0 * DIV)
        step = DUR[unit] if unit != 't' else 8
        n = int(beats * DIV) // step
        sc = self.key.scale_tones(raised7=not down)
        pcs = {pc: L for L, pc in sc}
        ms = [m for m in range(lo, hi + 1) if m % 12 in pcs]
        if down: ms = ms[::-1]
        if len(ms) > n:
            idx = [round(i * (len(ms) - 1) / (n - 1)) for i in range(n)]
            ms = [ms[i] for i in idx]
        for pid in _ids(targets):
            P = self.P(pid)
            pos = s + (n - len(ms)) * step
            evs = []
            for k, m in enumerate(ms):
                tup = None
                if unit == 't':
                    tup = ['start', 'mid', 'stop'][((pos - self.bars[bar]) // 8) % 3]
                evs.append(Ev(pos, step, [p_from(m, pcs[m % 12])], arts=set(arts), tup=tup))
                pos += step
            if len(evs) > 1:
                evs[0].ss = True; evs[-1].se = True
            for ev in evs: P.add(ev)
        if dyn:
            self.dyn(targets, s, dyn)

    def perc(self, pid, rhythm, b=None, dyn=None, hp=None, arts='', ferm_last=False):
        s, e = self.rng(b)
        att = self._attacks(s, e, rhythm)
        P = self.P(pid)
        evs = [Ev(pos, d, [(0, 60)], arts=set(a) | set(arts), trem=tr, tup=tup) for (pos, d, a, tr, tup) in att]
        if evs and ferm_last: evs[-1].arts.add('@')
        for ev in evs: P.add(ev)
        self._apply_common([pid], s, e, dyn, hp)

    def hit(self, pid, bar, beat=0, dur='q', arts='>', dyn=None, trem=0):
        pos = self.bars[bar] + int(beat * DIV)
        P = self.P(pid)
        d = _dur(dur.rstrip('.'), dur.count('.'))
        P.add(Ev(pos, d, [(0, 60)], arts=set(arts), trem=trem))
        if dyn: self.dyn([pid], pos, dyn)

    def timp(self, rhythm, b=None, dyn=None, hp=None, tone='root', arts='', ferm_last=False):
        s, e = self.rng(b)
        att = self._attacks(s, e, rhythm)
        if tone not in ('tonic', 'dom') and not self.pedal:
            att = self._split(att)
        P = self.P('timp')
        evs = []
        idx = 0
        for (pos, d, a, tr, tup) in att:
            c = self.chord_at(pos)
            if self.pedal and tone != 'root':
                L, pc = self.key.tone(*self.pedal) if isinstance(self.pedal, tuple) else self.key.tone(self.pedal)
            elif tone == 'alt' and idx % 2:
                L, pc = c.tones[2] if len(c.tones) > 2 and c.roles[2] == '5' else c.tones[0]
            elif tone == 'tonic':
                L, pc = self.key.tone(1)
            elif tone == 'dom':
                L, pc = self.key.tone(5)
            else:
                L, pc = c.tones[0]
            idx += 1
            ms = [m for m in range(38, 58) if m % 12 == pc]
            ref = P.lastbass or 45
            m = min(ms, key=lambda x: abs(x - ref))
            P.lastbass = m
            ev = Ev(pos, d, [p_from(m, L)], arts=set(a) | set(arts), trem=tr, tup=tup)
            if rhythm == 'sus' and evs and evs[-1].pitches == ev.pitches and evs[-1].end == pos:
                evs[-1].dur += d; continue
            evs.append(ev)
        if evs and ferm_last: evs[-1].arts.add('@')
        for ev in evs: P.add(ev)
        self._apply_common(['timp'], s, e, dyn, hp)

    def notes(self, pid, items, b=0, dyn=None, staff=1):
        """Notas absolutas: items = [(beat_offset, dur_letter, ['C4','E4'], arts)]"""
        P = self.P(pid)
        for it in items:
            off, dl, names = it[0], it[1], it[2]
            arts = it[3] if len(it) > 3 else ''
            pos = self.bars[b] + int(off * DIV)
            d = _dur(dl.rstrip('.'), dl.count('.'))
            P.add(Ev(pos, d, [pname(x) for x in names], staff=staff, arts=set(arts.replace('%', '')),
                     trem=3 if '%' in arts else 0))
        if dyn: self.dyn([pid], self.bars[b] + int(items[0][0] * DIV), dyn)


def _ids(x):
    if isinstance(x, str):
        return [x]
    out = []
    for t in x:
        out.append(t if isinstance(t, str) else t[0])
    return out
