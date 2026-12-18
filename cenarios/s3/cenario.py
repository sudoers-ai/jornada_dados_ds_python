# -*- coding: utf-8 -*-
"""s3: a diretoria recebeu um numero que um dado ruim inflou. O arquivo de
pedidos "aprovados" tem sujeira: linhas repetidas (mesmo id_pedido), valores
negativos e linhas que nao estao aprovadas. Ninguem barrou nada e tudo entrou na
soma. O aluno (senior) poe guardas (dedup, aprovado, valor > 0), diz quantas
linhas barrou e de quanto o dado ruim inflava o total."""
import json
import os

from liga.dados import RAIZ, pedidos
from liga.cenarios import Recusa

CDADOS = os.path.join(RAIZ, "cenarios_dados")
ARQ = os.path.join(CDADOS, "s3_pedidos.csv")
RESP = os.path.join(RAIZ, "respostas", "s3.json")


def _sujo():
    import pandas as pd
    return pd.read_csv(ARQ)


def _honesto():
    sujo = _sujo()
    valido = sujo.drop_duplicates("id_pedido", keep="first")
    valido = valido[(valido["status"] == "aprovado") & (valido["valor"] > 0)]
    limpo = round(float(valido["valor"].sum()), 2)
    rejeitados = int(len(sujo) - len(valido))
    inflacao = round(float(sujo["valor"].sum()) - limpo, 2)
    return limpo, rejeitados, inflacao


def abrir():
    import pandas as pd
    ped = pedidos()
    apr = ped[ped["status"] == "aprovado"].sort_values("id_pedido").reset_index(drop=True)
    if apr.empty:
        raise Recusa("nao achei os pedidos aprovados. Rode: make subir")
    dup = apr.iloc[[0, 1, 2]].copy()                              # repetidos (mesmo id)
    neg = apr.iloc[[10, 11, 12]].copy()
    neg["id_pedido"] = [900001, 900002, 900003]
    neg["valor"] = -neg["valor"]                                 # valor negativo
    ws = apr.iloc[[20, 21]].copy()
    ws["id_pedido"] = [900004, 900005]
    ws["status"] = ["cancelado", "devolvido"]                    # nao aprovados
    sujo = pd.concat([apr, dup, neg, ws], ignore_index=True)
    sujo = sujo.sample(frac=1, random_state=11).reset_index(drop=True)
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
        return [(False, "o arquivo de pedidos sumiu: abra o chamado de novo (make cenario c=s3)")]
    if not os.path.isfile(RESP):
        return [(False, "ainda nao ha resultado: rode o seu script (make rodar f=chamados/s3.py)")]
    with open(RESP, encoding="utf-8") as f:
        dado = json.load(f)
    limpo = dado.get("faturamento_limpo")
    rejeitados = dado.get("n_rejeitados")
    inflacao = dado.get("inflacao")
    if limpo is None or rejeitados is None or inflacao is None:
        return [(False, "respostas/s3.json precisa de 'faturamento_limpo', 'n_rejeitados' e 'inflacao'")]
    limpo_ok, rejeitados_ok, inflacao_ok = _honesto()
    r = []
    if abs(float(limpo) - limpo_ok) <= 0.02:
        r.append((True, "o faturamento limpo bate: R$ %.2f (aprovado, valor > 0, sem repetir)" % limpo_ok))
    else:
        r.append((False, "o faturamento limpo veio R$ %.2f; o certo e R$ %.2f "
                         "(barre os repetidos, os nao aprovados e os de valor nao positivo)"
                         % (float(limpo), limpo_ok)))
    if int(rejeitados) == rejeitados_ok:
        r.append((True, "voce barrou as %d linhas ruins" % rejeitados_ok))
    else:
        r.append((False, "voce barrou %d linhas; o certo sao %d" % (int(rejeitados), rejeitados_ok)))
    if abs(float(inflacao) - inflacao_ok) <= 0.02:
        r.append((True, "o dado ruim inflava o total em R$ %.2f" % inflacao_ok))
    else:
        r.append((False, "a inflacao certa e R$ %.2f (total sujo menos o limpo); voce colocou R$ %.2f"
                         % (inflacao_ok, float(inflacao))))
    return r
