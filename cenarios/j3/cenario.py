# -*- coding: utf-8 -*-
"""j3: o grafico de vendas diarias dos Eletronicos (julho) tem buracos: os dias
sem venda nao aparecem. A serie precisa de uma grade completa de dias, com 0
nos dias sem venda."""
import json
import os

from liga.dados import RAIZ, pedidos
from liga.cenarios import Recusa

CDADOS = os.path.join(RAIZ, "cenarios_dados")
ARQ = os.path.join(CDADOS, "j3_vendas_dia.csv")
RESP = os.path.join(RAIZ, "respostas", "j3.json")
DIAS_JULHO = 31


def _serie():
    ped = pedidos()
    el = ped[(ped["status"] == "aprovado") & (ped["categoria"] == "Eletronicos")
             & (ped["data"].dt.strftime("%Y-%m") == "2026-07")].copy()
    el["dia"] = el["data"].dt.strftime("%Y-%m-%d")
    return el.groupby("dia")["valor"].sum()


def abrir():
    serie = _serie()
    if serie.empty:
        raise Recusa("nao achei vendas de Eletronicos em julho. Rode: make subir")
    os.makedirs(CDADOS, exist_ok=True)
    serie.reset_index().rename(columns={"valor": "faturamento"}).to_csv(ARQ, index=False)
    if os.path.isfile(RESP):
        os.remove(RESP)


def desfazer():
    for p in (ARQ, RESP):
        if os.path.isfile(p):
            os.remove(p)


def conferir(aberto_em):
    if not os.path.isfile(ARQ):
        return [(False, "o arquivo da serie sumiu: abra o chamado de novo (make cenario c=j3)")]
    if not os.path.isfile(RESP):
        return [(False, "ainda nao ha resultado: rode o seu script (make rodar f=chamados/j3.py)")]
    with open(RESP, encoding="utf-8") as f:
        dado = json.load(f)
    dias, total = dado.get("dias"), dado.get("total")
    if dias is None or total is None:
        return [(False, "respostas/j3.json precisa das chaves 'dias' e 'total'")]
    esperado_total = round(float(_serie().sum()), 2)
    r = []
    if int(dias) == DIAS_JULHO:
        r.append((True, "a serie tem os %d dias de julho, inclusive os sem venda" % DIAS_JULHO))
    else:
        r.append((False, "a serie tem %d dias; julho tem %d (faltam os dias sem venda, com 0)"
                         % (int(dias), DIAS_JULHO)))
    if abs(float(total) - esperado_total) <= 0.02:
        r.append((True, "o total do mes continua R$ %.2f (preencher com 0 nao muda a soma)" % esperado_total))
    else:
        r.append((False, "o total do mês ficou em R$ %.2f e não bate: preencher os dias sem venda "
                         "com 0 não muda a soma" % float(total)))
    return r
