# -*- coding: utf-8 -*-
"""Layout e decoração de Engenhos e Ferrovias (EF01, EF02, EF03).

As quests de EF01 e as quests legadas (IDs 6C...) de EF02/EF03 são relidas dos arquivos e copiadas
verbatim por gen.py; aqui só se define onde cada uma fica e quais imagens decoram o capítulo.
As quests novas (7A...) de EF02/EF03 são posicionadas em chapters_b.py.
Tudo em unidades do FTB Quests. A arte sai de engenhos_art.py.
"""
import os
import re

from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ARTE = 'lilyvale:textures/quests/engenhos/'
PLACA_H = 0.55

# ------------------------------------------------------------ EF01 Oficina de Engenhos
# Árvore de progressão do Create, uma dependência por passo lógico, e grade em que toda linha é reta e
# liga vizinhos sem atravessar outra quest:
#   andesita na fileira 0 (água à esquerda, prensa, ferramentas, serra e construção móvel à direita);
#   moinho acima e vento abaixo da oficina; o ventilador fecha o canto entre moinho e prensa;
#   latão na fileira 2, saindo do misturador; cobre e fluidos descendo do misturador até o vapor.
EF01 = {
    # id                  (x, y)      dependências
    '6C11000000000003': ((-2, 0), ['6C11000000000001']),                       # Água em movimento
    '6C11000000000001': ((0, 0), []),                                          # Liga de andesita
    '6C11000000000002': ((2, 0), ['6C11000000000001']),                        # Oficina revestida
    '6C11000000000004': ((2, 2), ['6C11000000000002']),                        # Vento a favor
    '6C11000000000008': ((2, -2), ['6C11000000000002']),                       # Moinho de pedra
    '6C11000000000005': ((4, 0), ['6C11000000000002']),                        # Primeira prensa
    '6C11000000000009': ((4, -2), ['6C11000000000005', '6C11000000000008']),    # Vento que processa
    '6C11000000000006': ((6, 0), ['6C11000000000005']),                        # Ferramentas do engenheiro
    '6C1100000000001B': ((6, -2), ['6C11000000000006']),                       # Planta e canhão
    '6C1100000000000A': ((8, 0), ['6C11000000000006']),                        # Serra e broca
    '6C11000000000019': ((10, 0), ['6C1100000000000A']),                       # Construção móvel
    '6C1100000000000B': ((4, 2), ['6C11000000000005']),                        # Misturar e compactar
    '6C1100000000000C': ((6, 2), ['6C1100000000000B']),                        # Fogo e latão
    '6C11000000000012': ((8, 2), ['6C1100000000000C']),                        # Era do latão
    '6C11000000000013': ((10, 2), ['6C11000000000012']),                       # Braço que trabalha
    '6C11000000000014': ((12, 2), ['6C11000000000013']),                       # Mecanismo de precisão
    '6C11000000000015': ((14, 2), ['6C11000000000014']),                       # Controle fino
    '6C11000000000016': ((8, 4), ['6C11000000000012']),                        # Montagem pesada
    '6C1100000000000D': ((4, 4), ['6C1100000000000B']),                        # Revestimento de cobre
    '6C1100000000000E': ((4, 6), ['6C1100000000000D']),                        # Tubos sob pressão
    '6C1100000000000F': ((4, 8), ['6C1100000000000E']),                        # Reservatório
    '6C11000000000010': ((6, 8), ['6C1100000000000F']),                        # Encher e esvaziar
    '6C11000000000011': ((4, 10), ['6C1100000000000F']),                       # Vapor
    '6C11000000000017': ((8, 8), ['6C11000000000016', '6C11000000000010']),    # Obsidiana trabalhada
}
EF01_POS = {q: pos for q, (pos, _) in EF01.items()}
EF01_DEPS = {q: deps for q, (_, deps) in EF01.items()}

# ------------------------------------------------------------ EF02 Logística em Movimento
EF02_POS = {
    '6C11000000000007': (0, 0),     # Esteira de produção
    '6C1100000000001A': (2, 0),     # Contraption com inventário
    '6C11000000000020': (0, 2.6),   # Papelão que viaja
    '6C11000000000021': (2, 2.6),   # Entrega suspensa
    '6C11000000000022': (0, 4.6),   # Pedidos da fábrica
    '6C11000000000023': (2, 4.6),   # Estoque automático
    '6C11000000000018': (0, 7.2),   # Sinais e informação
}

# ------------------------------------------------------------ EF03 Estações e Ferrovias
EF03_POS = {
    '6C1100000000001C': (0, 0),
    '6C1100000000001D': (2, 0),
    '6C1100000000001E': (4, 0),
    '6C1100000000001F': (6, 0),
}


def set_deps(block, deps):
    """Troca a lista de dependências de um bloco de quest legado (em uma ou várias linhas)."""
    block = re.sub(r'^\t\t\tdependencies: \[.*?\]\n', '', block, count=1, flags=re.S | re.M)
    if not deps:
        return block
    linha = '\t\t\tdependencies: [' + ', '.join('"%s"' % d for d in deps) + ']\n'
    return block.replace('\t\t{\n', '\t\t{\n' + linha, 1)


def _w(png, h):
    with Image.open(os.path.join(ROOT, 'kubejs', 'assets', 'lilyvale', 'textures', 'quests', 'engenhos', png + '.png')) as im:
        return h * im.width / im.height


def placa_esq(png, x_quest, y, hover):
    """Plaquinha à esquerda de uma quest, com folga de 0,2 até a borda dela."""
    w = _w(png, PLACA_H)
    return (png, x_quest - 0.5 - 0.2 - w / 2, y, w, PLACA_H, hover)


def placa_em(png, x_esq, y, hover):
    """Plaquinha com a borda esquerda em x_esq."""
    w = _w(png, PLACA_H)
    return (png, x_esq + w / 2, y, w, PLACA_H, hover)


def placa_acima(png, y_fileira, hover):
    """Plaquinha acima de uma fileira, alinhada pela esquerda com a borda da primeira quest (x = -0,5)."""
    w = _w(png, PLACA_H)
    return (png, -0.5 + w / 2, y_fileira - 1.05, w, PLACA_H, hover)


def imagens():
    def img(png, x, y, h, hover, w=None):
        return (png, x, y, _w(png, h) if w is None else w, h if w is None else w * h, hover)

    ef01 = [
        img('titulo_oficina', 6.0, -4.2, 1.8, ['&b&lOficina de Engenhos', 'Da andesita ao latão']),
        img('roda_dagua', -1.4, -3.0, 2.4, ['Toda oficina começa com algo girando']),
        img('maquinario', 12.0, 6.4, 2.4, ['Andesita, latão e cobre trabalhando juntos']),
        placa_esq('placa_andesita', -2, 0, ['Liga de andesita, revestimento e a primeira prensa']),
        placa_em('placa_cinetica', 7.5, -1.0, ['Ferramentas, serras, brocas e construções móveis']),
        placa_em('placa_latao', 6.33, 1.0, ['Do misturador ao mecanismo de precisão']),
        placa_esq('placa_cobre', 4, 4, ['Tubos, tanques, bicas e vapor']),
    ]
    ef02 = [
        img('titulo_logistica', 2.0, -2.7, 1.8, ['&b&lLogística em Movimento', 'Esteiras, caixas e pedidos']),
        placa_acima('placa_esteiras', 0, ['Esteiras e contraptions com inventário']),
        placa_acima('placa_pacotes', 2.6, ['Embalar, enviar e pedir sem sair da fábrica']),
        placa_acima('placa_paineis', 7.2, ['Display links e placas de informação']),
        img('esteira', 6.7, 3.6, 2.0, ['Pacotes a caminho']),
    ]
    ef03 = [
        img('titulo_estacoes', 3.0, -3.1, 1.8, ['&b&lEstações e Ferrovias', 'Trilhos que ligam o vale']),
        placa_acima('placa_trilhos', 0, ['Do revestimento ao primeiro trem']),
        placa_acima('placa_rails', 2.6, ['Peças do Steam \'n\' Rails para a linha']),
        placa_acima('placa_acabamentos', 5.2, ['Detalhes opcionais para trens e estações']),
        placa_acima('placa_navegacao', 7.8, ['Rotas, painéis e relógios']),
        img('locomotiva', 10.4, 2.6, 2.6, ['Todos a bordo!']),
        img('relogio', 6.6, 7.8, 1.6, ['A estação abre na hora certa']),
        img('trilho', 6.0, 9.4, 0.96, ['Fim da linha, por enquanto']),
    ]
    return {code: [dict(path=ARTE + p + '.png', x=x, y=y, w=w, h=h, hover=hv) for p, x, y, w, h, hv in lst]
            for code, lst in (('EF01', ef01), ('EF02', ef02), ('EF03', ef03))}
