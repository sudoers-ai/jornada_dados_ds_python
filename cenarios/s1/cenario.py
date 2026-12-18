# -*- coding: utf-8 -*-
"""s1: o codigo da IA roda, mas o numero esta errado. A funcao sugerida pela IA
calcula a taxa de aprovacao, mas tira os devolvidos do denominador: divide os
aprovados por (total - devolvidos), em vez de pelo total. Roda sem erro e devolve
um numero mais alto. O aluno (senior) precisa achar o defeito, dar a taxa certa,
a que a IA devolve e a diferenca em pontos percentuais (a decisao: confiar ou nao)."""
import json
import os

from liga.dados import RAIZ, pedidos
from liga.cenarios import Recusa

CDADOS = os.path.join(RAIZ, "cenarios_dados")
ARQ_PED = os.path.join(CDADOS, "s1_pedidos.csv")
ARQ_IA = os.path.join(CDADOS, "s1_sugestao_ia.py")
RESP = os.path.join(RAIZ, "respostas", "s1.json")

CODIGO_IA = '''# -*- coding: utf-8 -*-
# Sugestao de um assistente de IA: a taxa de aprovacao dos pedidos.
# Roda sem erro. Sera que o numero esta certo?
def taxa_aprovacao(df):
    aprovados = (df["status"] == "aprovado").sum()
    base = df[df["status"] != "devolvido"]
    return aprovados / len(base)
'''


def _pedidos():
    import pandas as pd
    return pd.read_csv(ARQ_PED)


def _honesto():
    ped = _pedidos()
    aprovados = int((ped["status"] == "aprovado").sum())
    taxa = round(aprovados / len(ped), 4)
    base_ia = int((ped["status"] != "devolvido").sum())
    taxa_ia = round(aprovados / base_ia, 4)
    dif = round((taxa_ia - taxa) * 100, 2)
    return taxa, taxa_ia, dif


def abrir():
    ped = pedidos()
    if ped.empty:
        raise Recusa("nao achei os pedidos. Rode: make subir")
    os.makedirs(CDADOS, exist_ok=True)
    ped.to_csv(ARQ_PED, index=False)
    with open(ARQ_IA, "w", encoding="utf-8") as f:
        f.write(CODIGO_IA)
    if os.path.isfile(RESP):
        os.remove(RESP)


def desfazer():
    for p in (ARQ_PED, ARQ_IA, RESP):
        if os.path.isfile(p):
            os.remove(p)


def conferir(aberto_em):
    if not os.path.isfile(ARQ_PED):
        return [(False, "o arquivo de pedidos sumiu: abra o chamado de novo (make cenario c=s1)")]
    if not os.path.isfile(RESP):
        return [(False, "ainda nao ha resultado: rode o seu script (make rodar f=chamados/s1.py)")]
    with open(RESP, encoding="utf-8") as f:
        dado = json.load(f)
    taxa = dado.get("taxa_aprovacao")
    taxa_ia = dado.get("taxa_do_codigo_ia")
    dif = dado.get("diferenca_pontos_percentuais")
    if taxa is None or taxa_ia is None or dif is None:
        return [(False, "respostas/s1.json precisa de 'taxa_aprovacao', 'taxa_do_codigo_ia' e "
                        "'diferenca_pontos_percentuais'")]
    taxa_ok, taxa_ia_ok, dif_ok = _honesto()
    r = []
    if abs(float(taxa) - taxa_ok) <= 0.0001:
        r.append((True, "a taxa de aprovacao certa e %.4f (aprovados / TOTAL de pedidos)" % taxa_ok))
    else:
        r.append((False, "a taxa de aprovacao veio %.4f; o certo e %.4f (aprovados / TOTAL, "
                         "todos os status no denominador)" % (float(taxa), taxa_ok)))
    if abs(float(taxa_ia) - taxa_ia_ok) <= 0.0001:
        r.append((True, "o codigo da IA devolve %.4f (ele tira os devolvidos do denominador)" % taxa_ia_ok))
    else:
        r.append((False, "o codigo da IA devolve %.4f; voce colocou %.4f" % (taxa_ia_ok, float(taxa_ia))))
    if abs(float(dif) - dif_ok) <= 0.01:
        r.append((True, "a diferenca e de %.2f pontos percentuais: o numero da IA vem inflado" % dif_ok))
    else:
        r.append((False, "a diferenca certa e %.2f pontos percentuais; voce colocou %.2f" % (dif_ok, float(dif))))
    return r
