# -*- coding: utf-8 -*-
"""s2: o atributo usou o que ainda nao tinha acontecido. A media de valor dos
pedidos anteriores de cada cliente foi feita com a media de TODOS os pedidos do
cliente (inclusive os futuros): vazamento. O certo e, em cada pedido, a media so
dos pedidos ANTERIORES (point-in-time). O aluno (senior) entrega a soma da media
anterior e quantos pedidos vazavam informacao do futuro (a decisao: subir ou
segurar o atributo)."""
import json
import os

from liga.dados import RAIZ, pedidos
from liga.cenarios import Recusa

CDADOS = os.path.join(RAIZ, "cenarios_dados")
ARQ = os.path.join(CDADOS, "s2_pedidos.csv")
RESP = os.path.join(RAIZ, "respostas", "s2.json")


def _aprovados():
    import pandas as pd
    df = pd.read_csv(ARQ)
    df["data"] = pd.to_datetime(df["data"])
    return df.sort_values(["id_cliente", "data", "id_pedido"]).reset_index(drop=True)


def _honesto():
    import numpy as np
    apr = _aprovados()
    g = apr.groupby("id_cliente")["valor"]
    cnt = apr.groupby("id_cliente").cumcount()                 # pedidos ANTERIORES
    soma_ant = g.cumsum() - apr["valor"]                       # soma dos anteriores
    media_ant = soma_ant / cnt.replace(0, np.nan)
    geral = g.transform("mean")                                # media de TODOS (o vazamento)
    tem_anterior = cnt > 0
    soma = round(float(media_ant[tem_anterior].sum()), 2)
    vazaram = int((tem_anterior & ~np.isclose(media_ant.to_numpy(), geral.to_numpy(), equal_nan=True)).sum())
    return soma, vazaram


def abrir():
    ped = pedidos()
    apr = ped[ped["status"] == "aprovado"].copy()
    if apr.empty:
        raise Recusa("nao achei os pedidos aprovados. Rode: make subir")
    os.makedirs(CDADOS, exist_ok=True)
    apr.to_csv(ARQ, index=False)
    if os.path.isfile(RESP):
        os.remove(RESP)


def desfazer():
    for p in (ARQ, RESP):
        if os.path.isfile(p):
            os.remove(p)


def conferir(aberto_em):
    if not os.path.isfile(ARQ):
        return [(False, "o arquivo de pedidos sumiu: abra o chamado de novo (make cenario c=s2)")]
    if not os.path.isfile(RESP):
        return [(False, "ainda nao ha resultado: rode o seu script (make rodar f=chamados/s2.py)")]
    with open(RESP, encoding="utf-8") as f:
        dado = json.load(f)
    soma = dado.get("soma_media_anterior")
    vazaram = dado.get("n_pedidos_que_vazaram")
    if soma is None or vazaram is None:
        return [(False, "respostas/s2.json precisa de 'soma_media_anterior' e 'n_pedidos_que_vazaram'")]
    soma_ok, vazaram_ok = _honesto()
    r = []
    if abs(float(soma) - soma_ok) <= 0.02:
        r.append((True, "a soma da media anterior (point-in-time) bate: R$ %.2f" % soma_ok))
    else:
        r.append((False, "a soma da media anterior veio R$ %.2f; o certo e R$ %.2f "
                         "(em cada pedido, so os pedidos ANTERIORES do mesmo cliente)" % (float(soma), soma_ok)))
    if int(vazaram) == vazaram_ok:
        r.append((True, "%d pedidos vazavam informacao do futuro (a media deles mudou ao tirar os futuros)" % vazaram_ok))
    else:
        r.append((False, "voce disse %d pedidos vazando; o certo sao %d" % (int(vazaram), vazaram_ok)))
    return r
