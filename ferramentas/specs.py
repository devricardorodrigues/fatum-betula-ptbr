W = 'C:/Windows/Fonts/'
BK = W + 'BOOKOSBI.TTF'      # Bookman Old Style Bold Italic
BC = W + 'BOD_CB.TTF'        # Bodoni MT Condensed Bold (inclinada)
BCI = W + 'BOD_CBI.TTF'      # Bodoni MT Condensed Bold Italic
SHEAR = 0.2
OPT_SHADOW = [(1, 1, (8, 18, 20), 0.55, 0.6)]

def opt_common():
    s = dict(mode='light', t=22, shadows=OPT_SHADOW)
    return [
        dict(s, box=(12, 10, 160, 66), en='OPTIONS', pt='OPÇÕES', font=BCI, fit_v=(8, 70)),
        dict(s, box=(196, 12, 306, 33), en='BACK', pt='VOLTAR', font=BK, align='right', maxw=118),
        dict(s, box=(13, 64, 133, 90), en='Controls', pt='Controles', font=BK, maxw=140),
        dict(s, box=(161, 68, 274, 91), en='Resolution', pt='Resolução', font=BK, maxw=150),
        dict(s, box=(13, 89, 108, 113), en='Walk - WASD', pt='Andar - WASD', font=BC, shear=SHEAR, maxw=140),
        dict(s, box=(13, 116, 92, 141), en='Run - Shift', pt='Correr - Shift', font=BC, shear=SHEAR, maxw=140),
        dict(s, box=(13, 143, 126, 170), en='Inventory - Tab', pt='Inventário - Tab', font=BC, shear=SHEAR, maxw=145),
        dict(s, box=(161, 123, 240, 140), en='Fullscreen', pt='Tela Cheia', font=BK, maxw=95),
    ]

def opt_use(maxw):
    s = dict(mode='light', t=22, shadows=OPT_SHADOW)
    return dict(s, box=(13, 196, 133, 226), en='Use - Left Mouse', pt='Usar - Botão Esq.', font=BC, shear=SHEAR, maxw=maxw)

def opt_interact(maxw):
    s = dict(mode='light', t=22, shadows=OPT_SHADOW)
    return dict(s, box=(13, 170, 97, 193), en='Interact - E', pt='Interagir - E', font=BC, shear=SHEAR, maxw=maxw)

def opt_save():
    s = dict(mode='light', t=22, shadows=OPT_SHADOW)
    return dict(s, box=(140, 196, 253, 222), en='Save Menu - F5', pt='Menu Salvar - F5', font=BC, shear=SHEAR, maxw=150)

SPECS = {
    'OptionsUI': opt_common() + [opt_interact(145), opt_use(170)],
    'OptionsUI_2': opt_common() + [opt_interact(145), opt_use(122), opt_save()],
    'OptionsUI_3': opt_common() + [opt_interact(100), opt_use(122), opt_save(),
        dict(mode='light', t=22, shadows=OPT_SHADOW, box=(162, 143, 238, 153), en='Epilepsy Friendly', pt='Seguro para', font=BCI),
        dict(mode='light', t=22, shadows=OPT_SHADOW, box=(162, 153, 238, 168), en='Visuals', pt='Epilepsia', font=BK, maxw=80),
    ],
}

SPECS['OptionsUI_3'][0]['minw'] = 132
SPECS['OptionsUI'][0]['minw'] = 132
SPECS['OptionsUI_2'][0]['minw'] = 132

CAM = W + 'cambriai.ttf'
WARN_SH = [(1, 1, (0, 0, 0), 0.8, 0.8)]
def wl(box, en, pt, **k):
    return dict(dict(mode='light', t=25, align='center', font=CAM, shadows=WARN_SH), box=box, en=en, pt=pt, **k)
SPECS['EpilepsyWarning'] = [
    wl((58, 32, 264, 72), 'WARNING', 'AVISO'),
    wl((70, 74, 250, 95), 'This game contains', 'Este jogo contém'),
    wl((40, 95, 280, 115), 'flashing lights and images', 'luzes e imagens piscantes'),
    wl((40, 115, 282, 135), 'that may cause discomfort', 'que podem causar desconforto'),
    wl((20, 135, 300, 156), 'and potentially trigger seizures', 'e até desencadear convulsões'),
    wl((90, 156, 230, 176), 'for those with', 'em pessoas com'),
    wl((50, 176, 270, 199), 'photosensitive epilepsy.', 'epilepsia fotossensível.'),
]

TD = dict(mode='dark', t=30, font=BCI)
TITLE = [
    dict(TD, box=(132, 56, 276, 79), en='Fatum Betula, Fate Birch.', pt='Fatum Betula, Bétula do Destino.', maxw=182),
    dict(TD, box=(217, 99, 312, 121), en='Initium, Begin.', pt='Initium, Começar.', maxw=99),
    dict(TD, box=(65, 150, 162, 174), en='Options, Options.', pt='Options, Opções.'),
    dict(TD, box=(65, 202, 138, 227), en='Exitus, Exit.', pt='Exitus, Sair.'),
]
SPECS['TitleBG'] = TITLE
SPECS['TitleBG_LOAD'] = TITLE + [dict(mode='dark', t=18, font=W + 'BOD_BI.TTF', box=(203, 73, 290, 101), en='LOAD', pt='CARREGAR', maxw=114)]

PER = W + 'PER_____.TTF'
SPECS['MainUI2'] = [
    dict(mode='light', t=25, font=PER, box=(166, 13, 258, 38), en='OPTIONS', pt='OPÇÕES', align='center', fit_v=(12, 40)),
    dict(mode='light', t=25, font=PER, box=(263, 14, 307, 36), en='EXIT', pt='SAIR', align='center'),
]

def ld(box, flip=False):
    return dict(mode='light', t=7, med=31, font=PER, box=box, en='LOADING', pt='CARREGANDO', align='center', flip=flip, minw=150, maxw=160)
SPECS['LoadScreen_1_Small'] = [ld((84, 40, 246, 70)), ld((84, 71, 246, 99), True), ld((84, 130, 246, 160)), ld((84, 160, 246, 188), True)]

SB = W + 'SCHLBKB.TTF'
SPECS['SaveToggle_Load'] = [dict(mode='light', t=18, font=SB, box=(133, 12, 184, 32), en='Load', pt='Carregar', maxw=50, align='center')]
SPECS['SaveToggle_Save'] = [dict(mode='light', t=18, font=SB, box=(82, 12, 127, 32), en='Save', pt='Salvar', maxw=46, align='center')]

SPECS['EscToExit_Text'] = [dict(mode='light', t=20, font=W + 'calibri.ttf', box=(0, 0, 267, 20), en='Press Esc to exit full screen', pt='Pressione Esc para sair da tela cheia', maxw=266)]
TRANSPARENT = {'EscToExit_Text'}
SIZES = {'EscToExit_Text': '267x20'}

# --- ajustes finos ---
TITLE = [
    dict(TD, box=(132, 56, 276, 77), en='Fatum Betula, Fate Birch.', pt='Fatum Betula, Bétula do Destino.', maxw=182),
    dict(TD, box=(217, 100, 312, 121), en='Initium, Begin.', pt='Initium, Começar.', maxw=99),
    dict(TD, box=(66, 153, 162, 175), en='Options, Options.', pt='Options, Opções.'),
    dict(TD, box=(66, 207, 140, 228), en='Exitus, Exit.', pt='Exitus, Sair.'),
]
SPECS['TitleBG'] = TITLE
SPECS['TitleBG_LOAD'] = TITLE + [dict(mode='dark', t=18, font=W + 'BOD_BI.TTF', box=(203, 77, 290, 100), en='LOAD', pt='CARREGAR', maxw=114, scale_mul=0.85, dy=2)]
for s in SPECS['EpilepsyWarning']: s['fg_pct'] = 55
SPECS['MainUI2'] = [
    dict(mode='light', t=25, font=PER, box=(171, 16, 253, 34), en='OPTIONS', pt='OPÇÕES', align='center', fit_v=(12, 37), dx=0),
    dict(mode='light', t=25, font=PER, box=(265, 16, 306, 34), en='EXIT', pt='SAIR', align='center'),
]
TITLE[2]['box'] = (66, 153, 162, 172)
SPECS['TitleBG'] = TITLE
SPECS['TitleBG_LOAD'] = TITLE + [dict(mode='dark', t=18, font=W + 'BOD_BI.TTF', box=(203, 77, 290, 100), en='LOAD', pt='CARREGAR', maxw=106, scale_mul=0.85, dy=2, dx=-6)]
SPECS['MainUI2'][0]['bbox'] = (173, 17, 250, 32)
SPECS['MainUI2'][1]['bbox'] = (265, 17, 305, 32)
SPECS['SaveToggle_Load'][0].update(scale_mul=0.82, maxw=50)
SPECS['SaveToggle_Save'][0].update(scale_mul=0.88)
SPECS['EscToExit_Text'][0]['pt'] = 'Esc para sair da tela cheia'
for k in ('OptionsUI', 'OptionsUI_2', 'OptionsUI_3'): SPECS[k][0]['fit_v'] = (9, 67)
