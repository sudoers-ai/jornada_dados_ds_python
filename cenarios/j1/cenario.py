# -*- coding: utf-8 -*-
"""j1: o relatorio de julho nao fecha. O arquivo do financeiro traz TODOS os
pedidos de julho (inclusive cancelados e devolvidos); o faturamento tem que
contar so os aprovados."""
import json
import os

from liga.dados import RAIZ, pedidos
from liga.cenarios import Recusa

CDADOS = os.path.join(RAIZ, "cenarios_dados")
ARQ = os.path.join(CDADOS, "j1_relatorio.csv")
RESP = os.path.join(RAIZ, "respostas", "j1.json")


def _honesto():
    ped = pedidos()
    jul = ped[(ped["data"].dt.strftime("%Y-%m") == "2026-07") & (ped["status"] == "aprovado")]
    return round(float(jul["valor"].sum()), 2)


def abrir():
    ped = pedidos()
    jul = ped[ped["data"].dt.strftime("%Y-%m") == "2026-07"]
    if jul.empty:
        raise Recusa("nao achei os pedidos de julho. Rode: make subir")
    os.makedirs(CDADOS, exist_ok=True)
    jul.to_csv(ARQ, index=False)
    if os.path.isfile(RESP):
        os.remove(RESP)


def desfazer():
    for p in (ARQ, RESP):
        if os.path.isfile(p):
            os.remove(p)


def conferir(aberto_em):
    r = []
    if not os.path.isfile(ARQ):
        return [(False, "o arquivo do relatorio sumiu: abra o chamado de novo (make cenario c=j1)")]
    if not os.path.isfile(RESP):
        return [(False, "ainda nao ha resultado: rode o seu script (make rodar f=chamados/j1.py)")]
    with open(RESP, encoding="utf-8") as f:
        dado = json.load(f)
    valor = dado.get("faturamento_julho")
    if valor is None:
        return [(False, "respostas/j1.json precisa da chave 'faturamento_julho'")]
    esperado = _honesto()
    if abs(float(valor) - esperado) <= 0.02:
        r.append((True, "o faturamento de julho fecha: R$ %.2f (so os aprovados)" % esperado))
    else:
        r.append((False, "o faturamento de julho veio R$ %.2f; o certo, so com os aprovados, "
                         "e R$ %.2f" % (float(valor), esperado)))
    return r
