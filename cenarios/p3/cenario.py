# -*- coding: utf-8 -*-
"""p3: o ticket medio da diretoria nao bate. A diretoria tirou a media por
categoria e depois a media dessas medias (media de medias), que so bate com a
media geral se todas as categorias tiverem o mesmo numero de pedidos. O certo e
a media sobre os pedidos. O aluno entrega o valor certo e reproduz o da diretoria
(para explicar a diferenca)."""
import json
import os

from liga.dados import RAIZ, pedidos
from liga.cenarios import Recusa

CDADOS = os.path.join(RAIZ, "cenarios_dados")
ARQ = os.path.join(CDADOS, "p3_pedidos.csv")
RESP = os.path.join(RAIZ, "respostas", "p3.json")


def _aprovados():
    import pandas as pd
    return pd.read_csv(ARQ)


def _honesto():
    apr = _aprovados()
    geral = round(float(apr["valor"].mean()), 2)
    diretoria = round(float(apr.groupby("categoria")["valor"].mean().mean()), 2)
    return geral, diretoria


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
        return [(False, "o arquivo de pedidos sumiu: abra o chamado de novo (make cenario c=p3)")]
    if not os.path.isfile(RESP):
        return [(False, "ainda nao ha resultado: rode o seu script (make rodar f=chamados/p3.py)")]
    with open(RESP, encoding="utf-8") as f:
        dado = json.load(f)
    geral = dado.get("ticket_medio_geral")
    diretoria = dado.get("ticket_medio_por_categoria_media")
    if geral is None or diretoria is None:
        return [(False, "respostas/p3.json precisa das chaves 'ticket_medio_geral' e "
                        "'ticket_medio_por_categoria_media'")]
    geral_ok, diretoria_ok = _honesto()
    r = []
    if abs(float(geral) - geral_ok) <= 0.02:
        r.append((True, "o ticket medio geral esta certo: R$ %.2f (media sobre os pedidos)" % geral_ok))
    else:
        r.append((False, "o ticket medio geral veio R$ %.2f; o certo e R$ %.2f "
                         "(media sobre os pedidos, nao media de medias)" % (float(geral), geral_ok)))
    if abs(float(diretoria) - diretoria_ok) <= 0.02:
        r.append((True, "voce reproduziu o numero da diretoria: R$ %.2f (media das medias por categoria)" % diretoria_ok))
    else:
        r.append((False, "o numero da diretoria (media das medias por categoria) e R$ %.2f; "
                         "voce colocou R$ %.2f" % (diretoria_ok, float(diretoria))))
    return r
