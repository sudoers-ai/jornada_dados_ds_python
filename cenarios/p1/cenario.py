# -*- coding: utf-8 -*-
"""p1: o notebook leva uma hora. Para cada pedido, o autor conta quantos pedidos
tem valor MAIOR que o dele (a posicao do pedido pelo valor), com um laco dentro
de outro laco. Em poucos pedidos funciona; no historico inteiro demora. A conta
tem que sair IGUAL, mas rodar em segundos (vetorizada, sem o laco duplo)."""
import json
import os

from liga.dados import RAIZ, pedidos
from liga.cenarios import Recusa

CDADOS = os.path.join(RAIZ, "cenarios_dados")
ARQ = os.path.join(CDADOS, "p1_pedidos.csv")
RESP = os.path.join(RAIZ, "respostas", "p1.json")
REPETICOES = 5          # o historico do autor, repetido (volume para a lentidao aparecer)
LIMITE_S = 10.0         # folgado: a conta vetorizada leva uma fracao de segundo


def _honesto():
    import numpy as np
    import pandas as pd
    vals = pd.read_csv(ARQ)["valor"].to_numpy()
    ordenado = np.sort(vals)
    maiores = len(ordenado) - np.searchsorted(ordenado, vals, side="right")
    return int(maiores.sum())


def abrir():
    import pandas as pd
    ped = pedidos()
    if ped.empty:
        raise Recusa("nao achei os pedidos. Rode: make subir")
    grande = pd.concat([ped] * REPETICOES, ignore_index=True)
    grande["id_pedido"] = range(1, len(grande) + 1)
    os.makedirs(CDADOS, exist_ok=True)
    grande.to_csv(ARQ, index=False)
    if os.path.isfile(RESP):
        os.remove(RESP)


def desfazer():
    for p in (ARQ, RESP):
        if os.path.isfile(p):
            os.remove(p)


def conferir(aberto_em):
    if not os.path.isfile(ARQ):
        return [(False, "o arquivo de pedidos sumiu: abra o chamado de novo (make cenario c=p1)")]
    if not os.path.isfile(RESP):
        return [(False, "ainda nao ha resultado: rode o seu script (make rodar f=chamados/p1.py)")]
    with open(RESP, encoding="utf-8") as f:
        dado = json.load(f)
    soma = dado.get("soma_posicoes")
    segundos = dado.get("segundos")
    if soma is None or segundos is None:
        return [(False, "respostas/p1.json precisa das chaves 'soma_posicoes' e 'segundos'")]
    esperado = _honesto()
    r = []
    if int(soma) == esperado:
        r.append((True, "a soma das posicoes bate: %d" % esperado))
    else:
        r.append((False, "a soma das posicoes veio %d; o certo e %d (conte os pedidos com valor MAIOR que cada um)"
                         % (int(soma), esperado)))
    if float(segundos) <= LIMITE_S:
        r.append((True, "a conta rodou em %.2fs (menos de %.0fs)" % (float(segundos), LIMITE_S)))
    else:
        r.append((False, "a conta demorou %.1fs; precisa rodar em menos de %.0fs - troque o laco "
                         "dentro do laco por uma conta vetorizada (NumPy/pandas)" % (float(segundos), LIMITE_S)))
    return r
