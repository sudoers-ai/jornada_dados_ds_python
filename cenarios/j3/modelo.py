# -*- coding: utf-8 -*-
"""
Chamado j3: a serie de vendas diarias dos Eletronicos em julho.

Le o arquivo com o faturamento por dia e devolve a serie de julho. Rode com:

    make rodar f=chamados/j3.py

O grafico que sai dessa serie tem buracos: os dias sem venda somem. Rode,
confira (make conferir c=j3) e deixe todo dia de julho com uma linha.
"""
import json
import os

import pandas as pd

RAIZ = "/app"
serie = pd.read_csv(os.path.join(RAIZ, "cenarios_dados", "j3_vendas_dia.csv"))

# TODO: o arquivo so tem os dias COM venda. Monte a grade com todos os dias de
# julho (2026-07-01 a 2026-07-31) e preencha os dias sem venda com 0.
dias = int(len(serie))
total = round(float(serie["faturamento"].sum()), 2)

os.makedirs(os.path.join(RAIZ, "respostas"), exist_ok=True)
with open(os.path.join(RAIZ, "respostas", "j3.json"), "w", encoding="utf-8") as f:
    json.dump({"dias": dias, "total": total}, f)
print("dias:", dias, "total:", total)
