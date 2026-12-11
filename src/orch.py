"""Plantilla orquestal (orquesta mahleriana ampliada)."""
from engine import Part

BB = (1, 2)      # instrumentos en Sib: escrito = real + 2ª M
FH = (4, 7)      # en Fa: escrito = real + 5ª J
EB = (-2, -3)    # en Mib: escrito = real - 3ª m
O8U = (-7, -12)  # suena 8ª alta
O8D = (7, 12)    # suena 8ª baja


def build(S):
    def P(*a, **k):
        S.add_part(Part(*a, **k))
    # Maderas
    P('picc', 'Flautín', 'Fl.p.', 72, 'wind.flutes.flute.piccolo', 'G', 74, 106, O8U, pad=(76, 100), iname='Piccolo')
    P('fl', 'Flautas 1.2', 'Fl.', 73, 'wind.flutes.flute', 'G', 60, 96, pad=(67, 91), iname='Flute')
    P('fl3', 'Flauta 3', 'Fl.3', 73, 'wind.flutes.flute', 'G', 60, 93, pad=(64, 86), iname='Flute')
    P('ob', 'Oboes 1.2', 'Ob.', 68, 'wind.reed.oboe', 'G', 58, 89, pad=(64, 84), iname='Oboe')
    P('eh', 'Corno inglés', 'C.i.', 69, 'wind.reed.english-horn', 'G', 52, 79, FH, pad=(57, 74), iname='English Horn')
    P('ebcl', 'Clarinete en Mib', 'Cl.Mib', 71, 'wind.reed.clarinet.eflat', 'G', 55, 93, EB, pad=(67, 86), iname='E♭ Clarinet')
    P('cl', 'Clarinetes en Sib 1.2', 'Cl.', 71, 'wind.reed.clarinet.bflat', 'G', 50, 91, BB, pad=(57, 79), iname='B♭ Clarinet')
    P('bcl', 'Clarinete bajo en Sib', 'Cl.b.', 71, 'wind.reed.clarinet.bass', 'G', 34, 72, (8, 14),
      pad=(43, 62), bass=(34, 55))
    P('bsn', 'Fagotes 1.2', 'Fg.', 70, 'wind.reed.bassoon', 'F', 34, 72, pad=(45, 64), bass=(34, 53), iname='Bassoon')
    P('cbsn', 'Contrafagot', 'Cfg.', 70, 'wind.reed.contrabassoon', 'F', 22, 50, O8D, pad=(29, 45), bass=(23, 41), iname='Contrabassoon')
    # Metales
    P('hn1', 'Trompas en Fa 1.2', 'Tpa.1.2', 60, 'brass.french-horn', 'G', 41, 77, FH, pad=(57, 72), iname='Horn in F')
    P('hn3', 'Trompas en Fa 3.4', 'Tpa.3.4', 60, 'brass.french-horn', 'G', 36, 72, FH, pad=(50, 65), iname='Horn in F')
    P('hn5', 'Trompas en Fa 5.6', 'Tpa.5.6', 60, 'brass.french-horn', 'G', 41, 77, FH, pad=(57, 72), iname='Horn in F')
    P('hn7', 'Trompas en Fa 7.8', 'Tpa.7.8', 60, 'brass.french-horn', 'G', 36, 72, FH, pad=(50, 65), iname='Horn in F')
    P('tpt1', 'Trompetas en Sib 1.2', 'Tpt.1.2', 56, 'brass.trumpet.bflat', 'G', 55, 82, BB, pad=(62, 79), iname='B♭ Trumpet')
    P('tpt3', 'Trompetas en Sib 3.4', 'Tpt.3.4', 56, 'brass.trumpet.bflat', 'G', 55, 79, BB, pad=(58, 74), iname='B♭ Trumpet')
    P('tbn', 'Trombones 1.2', 'Tbn.', 57, 'brass.trombone', 'F', 40, 72, pad=(50, 67), bass=(40, 58), iname='Trombone')
    P('btbn', 'Trombón bajo', 'Tbn.b.', 57, 'brass.trombone.bass', 'F', 28, 65, pad=(40, 55), bass=(31, 50), iname='Bass Trombone')
    P('tba', 'Tuba', 'Tb.', 58, 'brass.tuba', 'F', 26, 58, pad=(36, 50), bass=(28, 45), iname='Tuba')
    # Percusión
    P('timp', 'Timbales', 'Timb.', 47, 'drum.timpani', 'F', 38, 57, iname='Timpani')
    P('bd', 'Gran cassa', 'G.c.', 0, 'drum.bass-drum', unp=35, iname='Concert Bass Drum')
    P('cym', 'Platillos', 'Ptos.', 0, 'metal.cymbal.crash', unp=49, iname='Cymbals')
    P('scym', 'Platillo suspendido', 'Pto.s.', 0, 'metal.cymbal.suspended', unp=57, iname='Suspended Cymbal')
    P('tt', 'Tam-tam', 'T-t.', 0, 'metal.tamtam', unp=52, iname='Tam-tam')
    P('sd', 'Caja', 'Cja.', 0, 'drum.snare-drum', unp=38, iname='Snare Drum')
    P('tri', 'Triángulo', 'Trgl.', 0, 'metal.triangle', unp=81, iname='Triangle')
    P('tamb', 'Pandereta', 'Pand.', 0, 'drum.tambourine', unp=54, iname='Tambourine')
    P('cow', 'Cencerros (Herdenglocken)', 'Cenc.', 0, 'metal.bells.cowbell', unp=56, iname='Cowbells')
    P('ham', 'Martillo', 'Mart.', 0, 'wood.hammer', unp=35, iname='Hammer')
    P('glock', 'Glockenspiel', 'Glock.', 9, 'pitched-percussion.glockenspiel', 'G', 79, 108, (-14, -24), iname='Glockenspiel')
    P('xyl', 'Xilófono', 'Xil.', 13, 'pitched-percussion.xylophone', 'G', 65, 108, O8U, iname='Xylophone')
    P('bells', 'Campanas tubulares', 'Camp.', 14, 'pitched-percussion.tubular-bells', 'G', 60, 77, pad=(62, 77), iname='Tubular Bells')
    # Teclados y arpa
    P('cel', 'Celesta', 'Cel.', 8, 'keyboard.celesta', 'G', 60, 108, O8U, pad=(72, 96), iname='Celesta')
    P('hp', 'Arpa', 'Arp.', 46, 'pluck.harp', 'G', 24, 103, staves=2, pad=(55, 79), bass=(31, 50), iname='Harp')
    P('org', 'Órgano', 'Órg.', 19, 'keyboard.organ.pipe', 'G', 24, 96, staves=2, pad=(55, 76), bass=(28, 48), iname='Pipe Organ')
    # Cuerdas
    P('vn1', 'Violines I', 'Vl.I', 48, 'strings.violin', 'G', 55, 103, pad=(67, 88), iname='Violins')
    P('vn2', 'Violines II', 'Vl.II', 48, 'strings.violin', 'G', 55, 96, pad=(60, 79), iname='Violins')
    P('va', 'Violas', 'Vla.', 48, 'strings.viola', 'C', 48, 86, pad=(53, 72), iname='Violas')
    P('vc', 'Violonchelos', 'Vc.', 48, 'strings.cello', 'F', 36, 79, pad=(45, 62), bass=(36, 55), iname='Violoncellos')
    P('cb', 'Contrabajos', 'Cb.', 48, 'strings.contrabass', 'F', 28, 55, O8D, bass=(28, 41), iname='Contrabasses')
    S.groups = [(1, 'picc', 'cbsn', 'bracket'), (2, 'hn1', 'tba', 'bracket'),
                (3, 'timp', 'bells', 'bracket'), (4, 'vn1', 'cb', 'bracket')]


WW = ['picc', 'fl', 'fl3', 'ob', 'eh', 'ebcl', 'cl', 'bcl', 'bsn', 'cbsn']
HNS = ['hn1', 'hn3', 'hn5', 'hn7']
TPTS = ['tpt1', 'tpt3']
LOWBR = ['tbn', 'btbn', 'tba']
STR = ['vn1', 'vn2', 'va', 'vc', 'cb']
