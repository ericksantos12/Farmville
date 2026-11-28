# -*- coding: utf-8 -*-
"""Primeiros Dias (PD04) e Vida no Campo (VC01, VC06). VC02–VC05 e VC07 ficam em chapters_farm.py."""
from core import Chapter
import chapters_tide



def build():
    out = []

    # ------------------------------------------------------------ PD04
    c = Chapter(0x01, 'PD04', 'tips_and_tricks', 'PD', 3, '&6&lTips & Tricks', 'vc_gliders:paraglider_wood')
    # Uma quest por mod, em favo de mel: hexágonos de ponta para cima (largura ~0,87 da altura), centros a
    # 1,0 na horizontal e 0,87 entre fileiras, que se alternam meia casa. Posições em unidades do FTB Quests.
    # As quests retiradas (retire) seguram os IDs no lugar, para as seguintes não perderem o progresso.
    favo = {'glider': (-0.5, -0.87), 'polaroid': (0.5, -0.87), 'bag': (-1.0, 0.0), 'compass': (0.0, 0.0),
            'chipped': (1.0, 0.0), 'carry': (-0.5, 0.87), 'scholar': (0.5, 0.87)}

    def dica(key, title, icon, tasks, desc, **kw):
        x, y = favo[key]
        c.q(key, 'A', title, icon, x / 2, y / 2, tasks, desc, shape='hexagon', **kw)

    dica('glider', '&6Asas de pano', 'vc_gliders:paraglider_wood', ['vc_gliders:paraglider_wood'], [
        'Um planador de madeira transforma qualquer morro em atalho. Equipe-o, salte e segure o pulo para abrir as asas.',
        'Ele plana, não sobe: escolha um ponto alto e poupe a durabilidade. Há versões de ferro, cobre e do Nether para voos mais longos; '
        'as receitas estão no EMI.',
    ])
    c.retire(tasks=1)   # glider2: planador de ferro
    c.retire(tasks=1)   # camera: câmera do Exposure, agora no capítulo Álbum do Vale
    c.retire(tasks=2)   # photo: foto e álbum, idem
    dica('bag', '&6Dormir sem voltar pra casa', 'comforts:sleeping_bag_white',
         ['tag:comforts:sleeping_bags|Obtenha um saco de dormir de qualquer cor'], [
        'O saco de dormir pula a noite sem mudar seu ponto de renascimento. Perfeito para expedições longas.',
        'Do mesmo mod vem a rede, que faz o contrário: dorme de dia e acorda à noite, pendurada entre duas cordas com prego. '
        'Confira as receitas no EMI.',
    ])
    c.retire(tasks=2)   # hammock: rede
    dica('compass', '&6Para que lado fica?', 'naturescompass:naturescompass', ['naturescompass:naturescompass'], [
        'A Bússola da Natureza procura biomas pelo nome. Clique com o botão direito, escolha o destino e siga a agulha.',
        'Combina bem com o Atlas de Descobertas, mas nenhum bioma é obrigatório.',
    ])
    dica('carry', '&6Mãos à obra', 'minecraft:chest', ['check:|Li a dica do Carry On'], [
        'Com as duas mãos vazias, agache e clique com o botão direito em um baú, barril ou animal pequeno para carregá-lo no colo, com todo o conteúdo.',
        'Você anda mais devagar enquanto carrega e alguns blocos e criaturas são bloqueados pela configuração do pack. Solte com o botão direito no chão.',
    ], sub='&7Dica de leitura', xp=0, optional=False)
    dica('chipped', '&6Mil caras para cada bloco', 'chipped:carpenters_table', ['chipped:carpenters_table'], [
        'O Chipped traz sete bancadas que trocam um bloco por variantes decorativas do mesmo material: tábuas entalhadas, '
        'pedras lavradas, vidros desenhados. Coloque os blocos na bancada, escolha o visual e retire; a troca é de um para um '
        'e dá para voltar ao original na mesma bancada.',
        'A Mesa de Carpinteiro (Carpenters Table) cuida da madeira. As outras seis cuidam de pedras, vidros, lãs, plantas, '
        'blocos especiais e redstone; as receitas de todas estão no EMI.',
    ])
    c.retire(tasks=7)   # chipped2: as sete bancadas
    dica('polaroid', '&6Foto na hora', 'exposure_polaroid:instant_camera', ['exposure_polaroid:instant_camera'], [
        'A Câmera Instantânea do Exposure Polaroid dispensa revelação e Sala Clara: carregue-a com chapas instantâneas, clique e a foto sai pronta, com moldura branca.',
        'Clique com as chapas na mão sobre a câmera para carregá-la; há chapas coloridas e em preto e branco. '
        'Filme, revelação e impressão ficam no capítulo Álbum do Vale.',
    ])
    dica('scholar', '&6Caderno caprichado', 'minecraft:writable_book', ['minecraft:writable_book'], [
        'Com o Scholar, o livro e pena ganha uma tela nova: cores e negrito, desfazer e refazer, marcador de página, inserir e remover páginas '
        'e até exportar ou importar o texto de um arquivo. Livros também podem ser tingidos com corante na bancada.',
        'Bom para diário de viagem, lista de encomendas ou receitas da casa. No atril, o livro mostra o título ao passar o mouse.',
    ])
    # Mural (primeiros_dias_art.py): bilhete com o título no alto e duas polaroides de cada lado do favo.
    for img, x, y, h, txt in (('mural_titulo', 0.0, -1.55, 1.1, ['&6&lTips & Tricks', 'Pequenos truques para o dia a dia']),
                              ('polaroide_planador', -1.65, -0.5, 1.1, ['Voe de morro em morro']),
                              ('polaroide_bussola', -1.65, 0.65, 1.1, ['Ache o bioma certo']),
                              ('polaroide_camera', 1.65, -0.5, 1.1, ['Foto na hora, sem laboratório']),
                              ('polaroide_chipped', 1.65, 0.65, 1.1, ['Dê outra cara ao bloco'])):
        c.image('lilyvale:textures/quests/primeiros_dias/%s.png' % img, x, y, None, h, txt)
    out.append(c)

    # ------------------------------------------------------------ VC01
    c = Chapter(0x02, 'VC01', 'caderno_de_receitas', 'VC', 0, '&a&lCaderno de Receitas', 'farmersdelight:cooking_pot')
    c.q('knife', 'A', '&aFaca na mão', 'farmersdelight:flint_knife', 0, 0,
        ['adv:farmersdelight:main/craft_knife|Obtenha uma faca de qualquer material'], [
        'A faca do Farmer\'s Delight colhe palha do capim, corta bolos e é a ferramenta da tábua de corte. A de pederneira já resolve.',
    ])
    c.q('board', 'A', '&aTábua de corte', 'farmersdelight:cutting_board', 1, 0,
        ['adv:farmersdelight:main/use_cutting_board|Corte algo na tábua de corte'], [
        'Coloque um ingrediente na tábua e clique com a faca. Carnes viram cortes, repolhos viram folhas e troncos podem ser descascados com machado.',
        'O EMI mostra o que cada ferramenta faz na tábua.',
    ], deps=['knife'])
    c.q('pot', 'A', '&aPanela no fogo', 'farmersdelight:cooking_pot', 2, 0,
        ['adv:farmersdelight:main/place_cooking_pot|Coloque uma panela de cozinha'], [
        'A panela precisa de calor por baixo: fogão, fogueira ou magma. Junte os ingredientes, o recipiente pedido pela receita (tigela, garrafa...) e espere.',
        "O fogão do Farmer's Delight também assa direto na chapa.",
    ])
    c.q('skillet', 'A', '&aFrigideira de respeito', 'farmersdelight:skillet', 3, 0, ['farmersdelight:skillet'], [
        'A frigideira frita no chão sobre uma fonte de calor ou na mão, perto do fogo. Também é uma arma surpreendentemente convincente.',
    ])
    c.q('nourish', 'M', '&6&lBarriga cheia, dia ganho', 'farmersdelight:beef_stew', 2, 1,
        ['adv:farmersdelight:main/eat_nourishing_food|Receba o efeito Nutrição de uma refeição'], [
        'Refeições completas dão Nutrição: a fome para de cair por um tempo. É o jeito do campo de dizer que você comeu direito.',
        'Ensopados, tortas e pratos de forno costumam render mais que um lanche rápido.',
    ], deps=['pot'])
    c.q('feast', 'C', '&dMesa posta', 'farmersdelight:roast_chicken_block', 2, 2,
        ['adv:farmersdelight:main/place_feast|Sirva um banquete na mesa'], [
        'Banquetes são pratos grandes colocados como bloco e servidos em porções: frango assado, presunto glaceado, abóbora recheada, torta do pastor...',
        'Convidar os vizinhos é opcional, mas recomendado.',
    ], deps=['nourish'])
    c.q('soil', 'C', '&dTerra que devolve', 'farmersdelight:rich_soil', 0, 2,
        ['adv:farmersdelight:main/place_organic_compost|Coloque composto orgânico', 'farmersdelight:rich_soil'], [
        'O composto orgânico amadurece sozinho até virar solo rico, mais rápido com água e cogumelos por perto. Plantas crescem melhor nele.',
    ])
    c.q('veggies', 'C', '&dHorta sortida', 'veggiesdelight:bellpepper', 4, 2,
        ['adv:veggiesdelight:main/r_all_veggies|Tenha todos os vegetais do Veggies Delight'], [
        'Pimentão, brócolis, couve-flor, alho, batata-doce, nabo, abobrinha e companhia nascem selvagens pelo mundo. Colha, replante e varie o cardápio.',
    ])
    c.q('kettle', 'A', '&aChaleira no fogo', 'farmersrespite:kettle', 5, 0, ['farmersrespite:kettle'], [
        'A chaleira do Farmer\'s Respite prepara chás e café. Como a panela, precisa de calor por baixo e de água dentro.',
    ])
    c.q('leaves', 'A', '&aFolhas no ponto', 'farmersrespite:green_tea_leaves', 5, 1,
        ['farmersrespite:green_tea_leaves', 'farmersrespite:coffee_beans'], [
        'Arbustos de chá e de café crescem selvagens. As folhas verdes podem secar e escurecer; os grãos de café pedem torra.',
        'As infusões em si ficam no álbum abaixo.',
    ], deps=['kettle'])
    c.q('jar', 'A', '&aPote de fermentar', 'vintagedelight:fermenting_jar', 7, 0,
        ['adv:vintagedelight:main/place_fermenting_jar|Coloque um pote de fermentação'], [
        'O Vintage Delight guarda a colheita em conserva. O pote de fermentação transforma ingredientes com tempo e paciência, sem fogo.',
        'As receitas e os tempos estão no EMI.',
    ])
    c.q('pickle', 'M', '&6&lDespensa viva', 'vintagedelight:pickled_onion', 7, 1,
        ['adv:vintagedelight:main/pickled_item|Obtenha uma conserva em picles'], [
        'Uma despensa com conservas atravessa qualquer inverno. Beterraba, cebola, ovo, pimenta: escolha a sua.',
    ], deps=['jar'])
    c.q('evap', 'A', '&aSal da casa', 'vintagedelight:evaporator', 8, 0,
        ['adv:vintagedelight:main/evaporator|Coloque um evaporador', 'vintagedelight:salt_dust'], [
        'O evaporador tira sal da água; o minério de sal também aparece em cavernas. Sal é a base de queijos curados e conservas.',
    ])
    fd = ('Uma página do caderno. '
          'A receita está no EMI.')
    c.gallery('fd', [
        'farmersdelight:bacon_and_eggs', 'farmersdelight:bacon_sandwich', 'farmersdelight:baked_cod_stew',
        'farmersdelight:barbecue_stick', 'farmersdelight:beef_stew', 'farmersdelight:bone_broth',
        'farmersdelight:cabbage_rolls', 'farmersdelight:chicken_sandwich', 'farmersdelight:chicken_soup',
        'farmersdelight:cod_roll', 'farmersdelight:dumplings', 'farmersdelight:egg_sandwich',
        'farmersdelight:fish_stew', 'farmersdelight:fried_rice', 'farmersdelight:fruit_salad',
        'farmersdelight:grilled_salmon', 'farmersdelight:hamburger', 'farmersdelight:honey_glazed_ham',
        'farmersdelight:kelp_roll', 'farmersdelight:mixed_salad', 'farmersdelight:mushroom_rice',
        'farmersdelight:mutton_wrap', 'farmersdelight:nether_salad', 'farmersdelight:noodle_soup',
        'farmersdelight:onion_soup', 'farmersdelight:pasta_with_meatballs', 'farmersdelight:pasta_with_mutton_chop',
        'farmersdelight:pumpkin_soup', 'farmersdelight:ratatouille', 'farmersdelight:roast_chicken',
        'farmersdelight:roasted_mutton_chops', 'farmersdelight:salmon_roll', 'farmersdelight:shepherds_pie',
        'farmersdelight:squid_ink_pasta', 'farmersdelight:steak_and_potatoes', 'farmersdelight:stuffed_potato',
    ], 0, 4, fd)
    c.gallery('ex', [
        'farmersdelight:apple_pie', 'farmersdelight:chocolate_pie', 'farmersdelight:sweet_berry_cheesecake',
        'farmersdelight:glow_berry_custard', 'farmersdelight:hot_cocoa', 'farmersdelight:apple_cider',
        'farmersrespite:green_tea', 'farmersrespite:black_tea', 'farmersrespite:coffee',
        'farmersrespite:rose_hip_tea', 'farmersrespite:coffee_cake', 'farmersrespite:rose_hip_pie',
        'farmersrespite:tea_curry', 'farmersrespite:blazing_chili',
        'oceansdelight:seagrass_salad', 'oceansdelight:squid_rings', 'oceansdelight:honey_fried_kelp',
        'oceansdelight:braised_sea_pickle', 'oceansdelight:fugu_roll', 'oceansdelight:bowl_of_guardian_soup',
        'veggiesdelight:cacciatore', 'veggiesdelight:broccoli_soup', 'veggiesdelight:cauliflower_kuku',
        'veggiesdelight:garlic_bread', 'veggiesdelight:sweet_potato_pancakes', 'veggiesdelight:turnip_beef_stew',
        'veggiesdelight:stuffed_zucchini_boat', 'veggiesdelight:vegetarian_burger',
        'vintagedelight:kimchi', 'vintagedelight:pickle', 'vintagedelight:century_egg',
        'vintagedelight:pad_thai', 'vintagedelight:stuffed_burrito', 'vintagedelight:overnight_oats',
        'vintagedelight:cheese_pasta', 'vintagedelight:surstromming',
    ], 8, 4, 'Doces, infusões, pratos do mar, da horta e da despensa. '
             'Consulte a receita e a estação de preparo no EMI.')
    out.append(c)

    # ------------------------------------------------------------ VC06
    c = Chapter(0x07, 'VC06', 'a_beira_dagua', 'VC', 5, '&a&lÀ Beira d\'Água', 'tide:fishing_journal')
    c.q('rod', 'A', '&aLinha na água', 'minecraft:fishing_rod', 0, 0, ['adv:tide:root|Obtenha uma vara de pesca'], [
        'Com o Tide, cada rio, lago, caverna e oceano tem seus próprios peixes, e clima, hora e profundidade mudam o que morde.',
    ])
    c.q('fish', 'M', '&6&lFisgou!', 'minecraft:cod', 0, 1,
        ['adv:minecraft:husbandry/fishy_business|Pesque um peixe'], [
        'O primeiro peixe do dia. Daqui em diante é paciência, isca e conversa fiada na beira d\'água.',
    ], deps=['rod'])
    c.q('bait', 'A', '&aIsca boa', 'tide:bait', 1, 0, ['adv:tide:get_bait|Obtenha uma isca'], [
        'Iscas aceleram a fisgada e algumas atraem peixes específicos. Elas vão no compartimento da vara, pela mesa de pesca.',
    ], deps=['rod'])
    c.q('journal', 'A', '&aDiário de pesca', 'tide:fishing_journal', 2, 0, ['tide:fishing_journal'], [
        'O diário do Tide registra cada espécie, onde vive e do que gosta. A grade abaixo resume o que cada peixe pede; o diário guarda os recordes.',
    ])
    c.q('half', 'M', '&6&lMeio diário', 'tide:fishing_journal', 2, 1,
        ['adv:tide:journal_halfway_completed|Complete metade do diário de pesca'], [
        'Metade das espécies registradas. Você já sabe ler a água melhor que muita gaivota.',
    ], deps=['journal'])
    c.q('full', 'C', '&dDiário completo', 'tide:fishing_journal', 2, 2,
        ['adv:tide:journal_completed|Complete o diário de pesca'], [
        'Todas as espécies, de todos os lugares. Um projeto para muitas estações, sem pressa nenhuma.',
    ], deps=['half'], xp=150)
    c.q('table', 'A', '&aMesa de pesca', 'tide:angling_table', 3, 0, ['tide:angling_table'], [
        'Na mesa de pesca você troca linha, anzol e boia da vara e guarda iscas nela.',
    ])
    c.q('tackle', 'A', '&aLinha e anzol', 'tide:fishing_hook', 4, 0, ['tide:fishing_line', 'tide:fishing_hook'], [
        'Linhas e anzóis mudam o comportamento da vara: mais sorte, mais alcance, resistência a lava. Boias são só charme, e charme conta.',
    ], deps=['table'])
    c.q('crate', 'C', '&dTesouro encharcado', 'tide:wooden_crate', 0, 3, ['adv:tide:pull_crate|Pesque um caixote'], [
        'Às vezes o que vem na linha não é peixe. Caixotes trazem materiais e surpresas do fundo.',
    ])
    c.q('legend', 'C', '&dHistória de pescador', 'tide:coelacanth', 1, 3,
        ['adv:tide:catch_legendary|Pesque um peixe lendário'], [
        'Peixes lendários existem, por mais que ninguém acredite na sua história. O diário dá pistas de onde e quando.',
    ])
    c.q('displayf', 'C', '&dTroféu na parede', 'tide:fish_display', 2, 3, ['tide:fish_display'], [
        'Um expositor para pendurar a melhor pescaria na parede da sala. Tamanho do peixe a critério do narrador.',
    ])
    c.q('lava', 'C', '&dPescaria quente', 'tide:lavaproof_hook', 4, 3, ['adv:tide:fish_in_lava|Pesque na lava'], [
        'Com o equipamento certo dá para pescar em lava. Os peixes de lá são exatamente tão esquisitos quanto você imagina.',
        'Especialização opcional: envolve o Nether e anzol à prova de lava.',
    ])
    c.q('void', 'C', '&dLinha no nada', 'tide:void_hook', 5, 3, ['adv:tide:fish_in_void|Pesque no vazio'], [
        'Pescar no vazio do End é para quem já pescou em todo o resto. Segure-se bem na borda.',
        'Especialização opcional: exige chegar ao End.',
    ])
    # A progressão fica no centro, entre os peixes em 3D; a grade de espécies vem abaixo.
    for q in c.quests:
        q['x'] += 14.0
    P = chapters_tide.ARTE
    c.image(P + 'titulo.png', 9.5, -2.6, None, 3.2, ['&b&lÀ Beira d\'Água', 'Uma quest para cada peixe do Tide'])
    for img, x, y, h, nome in (('coelacanth', 3.0, 1.5, 3.6, 'Coelacanth'), ('great_white_shark', 16.0, 1.5, 3.6, 'Great White Shark'),
                               ('sailfish', -2.6, 8.0, 4.0, 'Sailfish'), ('manta_ray', 21.6, 8.0, 3.6, 'Manta Ray'),
                               ('blazing_swordfish', 2.5, 17.6, 3.4, 'Blazing Swordfish'),
                               ('shadow_shark', 9.5, 17.6, 3.4, 'Shadow Shark'), ('dragon_fish', 16.5, 17.6, 3.4, 'Dragon Fish')):
        c.image(P + 'peixe_%s.png' % img, x, y, None, h, [nome])
    falta = chapters_tide.build(c)
    assert not falta, 'peixes do Tide fora da grade: %s' % ', '.join(falta)
    out.append(c)
    return out
