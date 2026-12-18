# -*- coding: utf-8 -*-
"""p2: o total por departamento nao fecha. A tabela de-para (categoria ->
departamento) tem uma categoria repetida. No merge, os pedidos dessa categoria
casam com as DUAS linhas e entram em dobro: o departamento dela e o total
incham. O certo e tirar a repeticao do de-para antes de juntar."""
import json
import os

from liga.dados import RAIZ, pedidos
from liga.cenarios import Recusa

CDADOS = os.path.join(RAIZ, "cenarios_dados")
ARQ_PED = os.path.join(CDADOS, "p2_pedidos.csv")
ARQ_DEP = os.path.join(CDADOS, "p2_departamentos.csv")
RESP = os.path.join(RAIZ, "respostas", "p2.json")

MAPA = [
    ("Eletronicos", "Tecnologia"), ("Informatica", "Tecnologia"),
    ("Moveis", "Casa"), ("Ferramentas", "Casa"), ("Automotivo", "Casa"), ("Pet", "Casa"),
    ("Livros", "Lazer"), ("Esportes", "Lazer"), ("Brinquedos", "Lazer"),
    ("Vestuario", "Pessoal"), ("Beleza", "Pessoal"),
    ("Alimentos", "Mercado"),
]
REPETIDA = ("Eletronicos", "Tecnologia")      # entra duas vezes no de-para


def _aprovados():
    import pandas as pd
    return pd.read_csv(ARQ_PED)


def _mapa_limpo():
    import pandas as pd
    return pd.read_csv(ARQ_DEP).drop_duplicates("categoria")


def _honesto():
    apr = _aprovados()
    mapa = _mapa_limpo()
    dep = apr.merge(mapa, on="categoria", how="left")
    fat = dep.groupby("departamento")["valor"].sum()
    return round(float(fat.get("Tecnologia", 0.0)), 2), round(float(fat.sum()), 2)


def abrir():
    import pandas as pd
    ped = pedidos()
    apr = ped[ped["status"] == "aprovado"].copy()
    if apr.empty:
        raise Recusa("nao achei os pedidos aprovados. Rode: make subir")
    os.makedirs(CDADOS, exist_ok=True)
    apr.to_csv(ARQ_PED, index=False)
    linhas = list(MAPA) + [REPETIDA]
    pd.DataFrame(linhas, columns=["categoria", "departamento"]).to_csv(ARQ_DEP, index=False)
    if os.path.isfile(RESP):
        os.remove(RESP)


def desfazer():
    for p in (ARQ_PED, ARQ_DEP, RESP):
        if os.path.isfile(p):
            os.remove(p)


def conferir(aberto_em):
    if not (os.path.isfile(ARQ_PED) and os.path.isfile(ARQ_DEP)):
        return [(False, "os arquivos do chamado sumiram: abra de novo (make cenario c=p2)")]
    if not os.path.isfile(RESP):
        return [(False, "ainda nao ha resultado: rode o seu script (make rodar f=chamados/p2.py)")]
    with open(RESP, encoding="utf-8") as f:
        dado = json.load(f)
    tec = dado.get("faturamento_tecnologia")
    total = dado.get("total_departamentos")
    if tec is None or total is None:
        return [(False, "respostas/p2.json precisa das chaves 'faturamento_tecnologia' e 'total_departamentos'")]
    tec_ok, total_ok = _honesto()
    r = []
    if abs(float(total) - total_ok) <= 0.02:
        r.append((True, "a soma dos departamentos fecha com o faturamento total: R$ %.2f" % total_ok))
    else:
        r.append((False, "a soma dos departamentos veio R$ %.2f; o faturamento total e R$ %.2f "
                         "(a categoria repetida no de-para dobra os pedidos dela)" % (float(total), total_ok)))
    if abs(float(tec) - tec_ok) <= 0.02:
        r.append((True, "o faturamento de Tecnologia esta certo: R$ %.2f" % tec_ok))
    else:
        r.append((False, "o faturamento de Tecnologia veio R$ %.2f; o certo e R$ %.2f" % (float(tec), tec_ok)))
    return r
