import sys, time
from engine import Score, DIV
import orch, common
import mvt1, mvt2, mvt3, mvt4
MV = sys.argv[1:] or ['1', '2', '3', '4']

def duration(S):
    # recorre marcas de tempo (texto) para estimar duración
    import re
    tempos = []
    for m in S.measures:
        for pos, x in m.gdirs:
            mm = re.search(r'<sound tempo="([\d.]+)"', x)
            if mm: tempos.append((pos, float(mm.group(1))))
    tempos.sort()
    total = 0.0; ti = 0; bpm = 100
    end = S.pos
    pts = tempos + [(end, None)]
    for (p, t), (p2, _) in zip(pts, pts[1:]):
        total += (p2 - p) / DIV / t * 60
    return total

S = Score('Sinfonía n.º 1 en re menor «Las campanas del abismo»', 'Claude · 2026')
S.cover = [('para gran orquesta', 16, 'subtitle'),
           ('I. Andante lugubre — Allegro con fuoco   ·   II. Valse fantastique — Ländler', 11, 'words'),
           ('III. Adagio lamentoso — Notturno   ·   IV. Finale: Marcia funebre — Allegro energico — Apoteosis', 11, 'words')]
orch.build(S)
marks = []
for k, mod in (('1', mvt1), ('2', mvt2), ('3', mvt3), ('4', mvt4)):
    if k in MV:
        n0 = len(S.measures); mod.build(S)
        marks.append((k, n0, len(S.measures)))
        print(f'mov. {k}: {len(S.measures) - n0} compases')
import audit; audit.audit(S, 40)
print('dinámicas re-escritas tras silencios:', S.restate_dynamics())
t = time.time()
print('compases:', len(S.measures), 'duración: %.1f min' % (duration(S) / 60))
S.write('/home/melvin/Documentos/melvin/proyectos_claude/96_sinfonia_tchai/build/sinfonia.musicxml')
import json
json.dump({'ends': [m[2] - 1 for m in marks][:-1], 'marks': marks, 'minutes': duration(S) / 60},
          open('/home/melvin/Documentos/melvin/proyectos_claude/96_sinfonia_tchai/build/meta.json', 'w'))
print('escrito en %.1fs' % (time.time() - t))
