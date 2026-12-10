# Gera PTBR.cs (biblioteca de tradução) a partir da tabela ferramentas/tr.py.
import os, sys, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'ferramentas')); from tr import T
# Nomes das fases mostrados nos espaços de salvamento ("Fase - hh:mm:ss").
SCENES = {'PlantRoom':'Sala da Planta','HubWorld':'Mundo Central','CherryBlossom':'Cerejeiras','CherryNightmare':'Pesadelo','EndingZone':'Zona Final','Island':'Ilha','OceanFloor':'Fundo do Mar','FourthWall':'Quarta Parede','Suburbia':'Subúrbio','House':'Casa','Autumn':'Outono','AutumnBasement':'Porão','AutumnChurch':'Igreja','AutumnWell':'Poço','TheLab':'Laboratório','Moon':'Lua','TitleScreen':'Título'}
q = lambda s: json.dumps(s, ensure_ascii=False)
pairs = [(en, pt) for en, pt in T if en != 'EMPTY']  # EMPTY vira VAZIO direto no código do jogo
rows = ',\n'.join(f'{q(a)}, {q(b)}' for a, b in pairs)
scn = ',\n'.join(f'{q(a)}, {q(b)}' for a, b in SCENES.items())
src = open(os.path.join(AQUI, 'Helper.cs.tpl'), encoding='utf-8').read().replace('/*ROWS*/', rows).replace('/*SCENES*/', scn)
open(os.path.join(AQUI, 'PTBR.cs'), 'w', encoding='utf-8').write(src)
print(len(pairs), 'frases')
