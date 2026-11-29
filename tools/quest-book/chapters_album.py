# -*- coding: utf-8 -*-
"""O Mundo Lá Fora: MF05 Álbum do Vale (Exposure).

Receitas, tags e avanços conferidos no Exposure 1.9.24: câmera, rolos de filme, revelação com poções
(film_developing), Laboratório Fotográfico (Lightroom) e os avanços da pasta adventure.
A câmera instantânea (Exposure Polaroid) fica em Tips & Tricks. A decoração sai de album_art.py.
"""
import os

from PIL import Image

from core import ROOT, Chapter

ARTE = 'lilyvale:textures/quests/album/'


def build():
    out = []

    # ------------------------------------------------------------ MF05
    c = Chapter(0x21, 'MF05', 'album_do_vale', 'MF', 4, '&3&lÁlbum do Vale', 'exposure:camera')

    # Câmera e filme
    c.q('camera', 'A', '&3Diga xis', 'exposure:camera', 0, 0, ['exposure:camera'], [
        'A câmera do Exposure tira fotos de verdade do seu mundo, que depois viram itens: dá para emoldurar, guardar num álbum e dar de presente.',
        'Ela sai de ferro, um vidro, uma alavanca e um botão. Agachado, use a câmera para abrir os encaixes: filme, flash '
        '(lâmpada de redstone), lente (luneta) e filtro (painel de vidro). Também dá para clicar com a peça na mão sobre a câmera.',
    ])
    c.q('film', 'A', '&3Rolo de filme', 'exposure:black_and_white_film', 1, 0,
        ['tag:exposure:film_rolls|Um rolo de filme de qualquer tipo'], [
        'O filme preto e branco leva ferro, farinha de osso, pólvora e alga seca. O colorido troca o ferro por ouro e a farinha '
        'por lápis-lazúli. As versões de alta sensibilidade enxergam melhor no escuro.',
        'Encaixe o rolo na câmera. Cada foto ocupa um quadro; o rolo mostra quantos ainda restam.',
    ], deps=['camera'])
    c.q('shot', 'A', '&3Primeiro clique', 'exposure:camera', 2, 0,
        ['adv:exposure:adventure/exposure|Exponha um quadro do filme'], [
        'Use a câmera para olhar pelo visor, enquadre e clique. Com uma lente encaixada, a roda do mouse aproxima a imagem.',
        'A foto ainda não existe: ela fica gravada no filme até ser revelada e impressa.',
    ], deps=['film'])

    # Laboratório
    c.q('lightroom', 'A', '&3Sala Clara', 'exposure:lightroom', 0, 2, ['exposure:lightroom'], [
        'A Sala Clara (Lightroom) é o laboratório onde o filme vira fotografia. A receita leva tábuas, um alçapão de ferro e '
        'uma tocha de redstone.',
        'Ela precisa de luz para imprimir: deixe-a num lugar bem iluminado.',
    ])
    c.q('develop', 'A', '&3Revelação', 'exposure:developed_black_and_white_film',
        1, 2, ['tag:exposure:developed_film_rolls|Revele um rolo de filme'], [
        'Filme exposto precisa ser revelado na bancada, junto com poções. O preto e branco pede um frasco de água. O colorido '
        'passa por três banhos: poção estranha, espessa e mundana.',
        'O próprio rolo mostra no tooltip a etapa da revelação e a poção que falta.',
    ], deps=['lightroom'])
    c.q('print', 'M', '&6&lMomento guardado', 'exposure:photograph', 2, 2,
        ['adv:exposure:adventure/moment_in_time|Imprima uma fotografia'], [
        'Coloque na Sala Clara o filme revelado, papel e os corantes: preto basta para o preto e branco; o colorido pede também '
        'ciano, magenta e amarelo. Escolha o quadro e clique em imprimir.',
        'A fotografia sai como item. Clique com ela na mão para vê-la grande.',
    ], deps=['develop'])

    # Álbum e paredes
    c.q('album', 'C', '&dÁlbum de fotos', 'exposure:album', 0, 4, ['exposure:album'], [
        'O álbum guarda as fotos página por página, cada uma com uma anotação. Pronto, pode ser assinado com título e autor. '
        'Sai de um livro e pena com uma membrana de phantom.',
    ])
    c.q('frame', 'C', '&dNa parede da sala', 'exposure:photograph_frame', 1, 4, ['exposure:photograph_frame'], [
        'O Frame de Fotografia pendura a foto na parede, como um quadro. Há também a versão de vidro, mais discreta.',
    ])
    c.q('aged', 'C', '&dFoto antiga', 'exposure:aged_photograph', 2, 4, ['exposure:aged_photograph'], [
        'Uma fotografia, corante marrom e um pincel na bancada envelhecem a foto, com tom de sépia. A original não volta, '
        'então faça uma cópia antes: na bancada, a foto com papel e os corantes preto, ciano, magenta e amarelo sai em dobro.',
    ])

    # Desafios
    desafios = [
        ('selfie', '&dSorria para você', 'exposure:camera', 'spotlight', 'Tire uma selfie',
         'Olhando pelo visor, a tecla do modo selfie vira a câmera para você, em terceira pessoa. A tecla aparece no tooltip da câmera.'),
        ('flash', '&dLuz no escuro', 'minecraft:redstone_lamp', 'lights_up', 'Use o flash no escuro',
         'Encaixe uma lâmpada de redstone como flash e fotografe num lugar bem escuro.'),
        ('filter', '&dSeparando a luz', 'minecraft:red_stained_glass_pane', 'splitting_the_photon',
         'Fotografe com filtro de cor em filme preto e branco',
         'Com filme preto e branco, encaixe um painel de vidro vermelho, verde ou azul como filtro e fotografe.'),
        ('chroma', '&dCor em três camadas', 'minecraft:tinted_glass', 'complex_composite_compound',
         'Imprima uma foto pelo processo cromático',
         'Ponha vidro fumê em cima da Sala Clara para imprimir pelo processo cromático: cada canal de cor sai numa folha, '
         'e as três juntas viram uma fotografia.'),
        ('family', '&dRetrato de família', 'exposure:camera_stand', 'family_portrait', 'Fotografe a família inteira',
         'Monte a câmera num tripé (Camera Stand), ligue o temporizador e entre na foto com um gato e um lobo domados.'),
        ('void', '&dPostal do fim', 'minecraft:end_stone', 'void', 'Tire uma foto no End',
         'Leve a câmera ao End e registre a paisagem mais estranha do jogo.'),
        ('wild', '&dArquivo da vida selvagem', 'minecraft:spyglass', 'wildlife_archivist', 'Fotografe todos os animais selvagens',
         'Um retrato de cada animal selvagem do jogo. É uma coleção para a vida inteira.'),
    ]
    # Quatro em cima, três embaixo, intercalados meia casa: o bloco fica centrado no eixo das fileiras (x = 1).
    for n, (key, title, icon, adv, task, text) in enumerate(desafios):
        x, y = (n - 0.5, 5) if n < 4 else (n - 4, 6)
        c.q(key, 'C', title, icon, x, y, ['adv:exposure:adventure/%s|%s' % (adv, task)], [text])

    # Decoração (album_art.py). Tudo alinhado ao eixo das fileiras (x = 1, unidades de grade): título e negativo
    # centrados nele, uma etiqueta centrada acima de cada bloco e, ao lado das duas primeiras fileiras, a câmera
    # à esquerda e o varal à direita, com a mesma folga até as quests.
    EIXO = 1.0
    c.image(ARTE + 'titulo.png', EIXO, -2.3, None, 2.0, ['&3&lÁlbum do Vale', 'Cada clique, uma lembrança'])
    for img, y, dica in (('etiqueta_camera', -0.6, 'Câmera, filme e o primeiro clique'),
                         ('etiqueta_laboratorio', 1.4, 'Do filme à fotografia'),
                         ('etiqueta_album', 3.4, 'Álbum e desafios opcionais para quem já fotografa')):
        c.image(ARTE + img + '.png', EIXO, y, None, 0.45, [dica])
    folga = 0.6
    with Image.open(os.path.join(ROOT, 'kubejs', 'assets', 'lilyvale', 'textures', 'quests', 'album', 'camera.png')) as im:
        wc = 2.2 * im.width / im.height
    with Image.open(os.path.join(ROOT, 'kubejs', 'assets', 'lilyvale', 'textures', 'quests', 'album', 'varal.png')) as im:
        wv = 2.4 * im.width / im.height
    c.image(ARTE + 'camera.png', -0.25 - folga - wc / 2, 1.0, wc, 2.2, ['A câmera do Exposure', 'Filme, flash, lente e filtro'])
    c.image(ARTE + 'varal.png', 2.25 + folga + wv / 2, 1.0, wv, 2.4, ['Fotos secando no varal'])
    c.image(ARTE + 'negativo.png', EIXO, 7.3, 7.6, None, ['Negativos do vale'])
    out.append(c)
    return out
