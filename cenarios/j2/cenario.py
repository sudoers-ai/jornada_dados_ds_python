# -*- coding: utf-8 -*-
"""j2: a lista de clientes VIP veio com gente repetida. O arquivo de pedidos
exportado tem linhas duplicadas; a contagem por cliente infla."""
import json
import os

from liga.dados import RAIZ, pedidos
from liga.cenarios import Recusa

CDADOS = os.path.join(RAIZ, "cenarios_dados")
ARQ = os.path.join(CDADOS, "j2_pedidos.csv")
RESP = os.path.join(RAIZ, "respostas", "j2.json")
MINIMO = 12


def _honesto():
    ped = pedidos()
    apr = ped[ped["status"] == "aprovado"]
    por_cliente = apr.groupby("id_cliente")["id_pedido"].nunique()
    return int((por_cliente >= MINIMO).sum())


def abrir():
    import pandas as pd
    ped = pedidos()
    apr = ped[ped["status"] == "aprovado"].copy()
    if apr.empty:
        raise Recusa("nao achei os pedidos aprovados. Rode: make subir")
    extras = apr.sample(n=300, random_state=7)
    sujo = pd.concat([apr, extras], ignore_index=True)
    sujo = sujo.sample(frac=1, random_state=3).reset_index(drop=True)
    os.makedirs(CDADOS, exist_ok=True)
    sujo.to_csv(ARQ, index=False)
    if os.path.isfile(RESP):
        os.remove(RESP)


def desfazer():
    for p in (ARQ, RESP):
        if os.path.isfile(p):
            os.remove(p)


def conferir(aberto_em):
    if not os.path.isfile(ARQ):
        return [(False, "o arquivo de pedidos sumiu: abra o chamado de novo (make cenario c=j2)")]
    if not os.path.isfile(RESP):
        return [(False, "ainda nao ha resultado: rode o seu script (make rodar f=chamados/j2.py)")]
    with open(RESP, encoding="utf-8") as f:
        dado = json.load(f)
    n = dado.get("n_vip")
    if n is None:
        return [(False, "respostas/j2.json precisa da chave 'n_vip'")]
    esperado = _honesto()
    if int(n) == esperado:
        return [(True, "a lista VIP tem %d clientes, cada um contado uma vez" % esperado)]
    return [(False, "a lista VIP veio com %d clientes; o certo, sem as linhas repetidas, "
                   "sao %d (clientes com %d+ pedidos aprovados)" % (int(n), esperado, MINIMO))]
