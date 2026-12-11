"""Post-proceso del .mscz importado por MuseScore:
 - técnicas de ejecución reales (pizz./arco/con sord./senza sord./col legno/sul pont.) para la reproducción
 - saltos de sección (con pausa) entre movimientos
 - estilo de grabado: A3, pentagramas reducidos, ocultar pentagramas vacíos
"""
import re, sys, zipfile, shutil, os

TECH = {'pizz.': 'pizzicato', 'arco': 'natural', 'con sord.': 'mute', 'senza sord.': 'open',
        'col legno': 'col_legno', 'col legno battuto': 'col_legno', 'sul pont.': 'sul_ponticello',
        'ord.': 'natural', 'gestopft': 'mute', 'offen': 'open', 'senza sord., flautando': 'open'}

STYLE = {
    'pageWidth': '11.6929', 'pageHeight': '16.5354', 'pagePrintableWidth': '10.8929',
    'pageEvenLeftMargin': '0.4', 'pageOddLeftMargin': '0.4',
    'pageEvenTopMargin': '0.35', 'pageOddTopMargin': '0.35',
    'pageEvenBottomMargin': '0.35', 'pageOddBottomMargin': '0.35',
    'staffDistance': '5', 'akkoladeDistance': '5', 'maxAkkoladeDistance': '5',
    'minSystemDistance': '7', 'maxSystemDistance': '14', 'staffUpperBorder': '5', 'staffLowerBorder': '5',
    'hideEmptyStaves': '1', 'dontHideStavesInFirstSystem': '1',
    'measureNumberInterval': '1', 'measureNumberSystem': '0',
    'enableVerticalSpread': '1', 'minStaffSpread': '3.5', 'maxStaffSpread': '8',
    'lastSystemFillLimit': '0', 'showMeasureNumberOne': '0',
}
SPATIUM_MM = '1.25'


def tech(mscx):
    def r(m):
        body = m.group(1)
        t = re.search(r'<text>(?:<i>)?(.*?)(?:</i>)?</text>', body)
        if t and t.group(1) in TECH:
            return f'<PlayTechAnnotation>\n<playTechType>{TECH[t.group(1)]}</playTechType>{body}</PlayTechAnnotation>'
        return m.group(0)
    return re.sub(r'<StaffText>(.*?)</StaffText>', r, mscx, flags=re.S)


def section_breaks(mscx, last_measures, pause=4.0):
    """Inserta saltos de sección tras los compases (índices 0-based) del primer pentagrama."""
    i = mscx.find('<Staff id="1">', mscx.find('</Part>', mscx.rfind('<Part')))
    if i < 0:
        i = mscx.find('<Staff id="1">', mscx.find('<Order'))
    end = mscx.find('</Staff>', i)
    body = mscx[i:end]
    idx = [m.start() for m in re.finditer(r'<Measure[ >]', body)]
    ins = []
    for k in last_measures:
        if k < len(idx):
            ins.append(idx[k])
    for p in sorted(ins, reverse=True):
        # inmediatamente después de la etiqueta de apertura del compás
        q = body.find('>', p) + 1
        lb = (f'\n        <LayoutBreak>\n          <subtype>section</subtype>\n          <pause>{pause}</pause>\n'
              f'          </LayoutBreak>')
        body = body[:q] + lb + body[q:]
    return mscx[:i] + body + mscx[end:]


def style(mss):
    for k, v in STYLE.items():
        if f'<{k}>' in mss:
            mss = re.sub(rf'<{k}>[^<]*</{k}>', f'<{k}>{v}</{k}>', mss)
        else:
            mss = mss.replace('</Style>', f'    <{k}>{v}</{k}>\n  </Style>')
    if '<Spatium>' in mss:
        mss = re.sub(r'<Spatium>[^<]*</Spatium>', f'<Spatium>{SPATIUM_MM}</Spatium>', mss)
    else:
        mss = mss.replace('</Style>', f'    <Spatium>{SPATIUM_MM}</Spatium>\n  </Style>')
    return mss


COVER = """<VBox>
        <height>255</height>
        <Text>
          <style>title</style>
          <offset x="0" y="55"/>
          <text><font size="34"/>Sinfonía n.º 1 en re menor
<font size="26"/><i>«Las campanas del abismo»</i></text>
          </Text>
        <Text>
          <style>subtitle</style>
          <offset x="0" y="105"/>
          <text><font size="15"/>para gran orquesta

<font size="13"/>I. Andante lugubre — Allegro con fuoco
II. Valse fantastique — Ländler — Valse triste
III. Adagio lamentoso — Notturno
IV. Finale: Marcia funebre — Allegro energico — Apoteosis

<font size="11"/><i>Duración aproximada: 45 minutos</i></text>
          </Text>
        <Text>
          <style>subtitle</style>
          <offset x="0" y="175"/>
          <text><font size="18"/>Claude · 2026</text>
          </Text>
        <Text>
          <style>lyricist</style>
          <offset x="0" y="238"/>
          <text><font size="10"/><b>Plantilla orquestal</b>
Flautín, 3 flautas, 2 oboes, corno inglés, clarinete en Mib, 2 clarinetes en Sib, clarinete bajo, 2 fagotes, contrafagot
8 trompas en Fa, 4 trompetas en Sib (una fuera de escena), 2 trombones, trombón bajo, tuba
Timbales, gran cassa, platillos, platillo suspendido, tam-tam, caja, triángulo, pandereta,
cencerros (Herdenglocken), martillo, glockenspiel, xilófono, campanas tubulares
Celesta, arpa, órgano — Cuerdas</text>
          </Text>
        <LayoutBreak>
          <subtype>page</subtype>
          </LayoutBreak>
        </VBox>"""


def cover(mscx):
    i = mscx.find('<VBox>')
    if i < 0:
        return mscx
    j = mscx.find('</VBox>', i) + len('</VBox>')
    return mscx[:i] + COVER + mscx[j:]


def process(src, dst, last_measures):
    tmp = dst + '.d'
    shutil.rmtree(tmp, ignore_errors=True)
    with zipfile.ZipFile(src) as z:
        z.extractall(tmp)
        names = z.namelist()
    mscx = [n for n in names if n.endswith('.mscx') and '/' not in n][0]
    p = os.path.join(tmp, mscx)
    s = open(p, encoding='utf-8').read()
    s = tech(s)
    s = cover(s)
    s = section_breaks(s, last_measures)
    # el estilo también vive dentro del mscx
    s = re.sub(r'(<Style>.*?</Style>)', lambda m: style(m.group(1)), s, count=1, flags=re.S)
    open(p, 'w', encoding='utf-8').write(s)
    sp = os.path.join(tmp, 'score_style.mss')
    if os.path.exists(sp):
        txt = open(sp, encoding='utf-8').read()
        with open(sp, 'w', encoding='utf-8') as f:
            f.write(style(txt))
    if os.path.exists(dst):
        os.remove(dst)
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
        for n in names:
            fp = os.path.join(tmp, n)
            if os.path.isdir(fp):
                continue
            z.write(fp, n)
    shutil.rmtree(tmp)


if __name__ == '__main__':
    process(sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3:]])
