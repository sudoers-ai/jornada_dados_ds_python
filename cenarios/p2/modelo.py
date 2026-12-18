# -*- coding: utf-8 -*-
"""
Chamado p2: faturamento por departamento.

Junta os pedidos aprovados com a tabela de-para (categoria -> departamento) e
soma por departamento. Rode com:

    make rodar f=chamados/p2.py

A soma dos departamentos esta dando MAIOR que o faturamento total, o que e
impossivel. Rode, confira (make conferir c=p2) e descubra o furo no de-para.
"""
import json
import os

import pandas as pd

RAIZ = "/app"
apr = pd.read_csv(os.path.join(RAIZ, "cenarios_dados", "p2_pedidos.csv"))
mapa = pd.read_csv(os.path.join(RAIZ, "cenarios_dados", "p2_departamentos.csv"))

# TODO: o de-para tem uma categoria repetida. O merge casa os pedidos dela com as
# DUAS linhas e conta em dobro. Tire a repeticao antes de juntar.
dep = apr.merge(mapa, on="categoria", how="left")
fat = dep.groupby("departamento")["valor"].sum()

os.makedirs(os.path.join(RAIZ, "respostas"), exist_ok=True)
with open(os.path.join(RAIZ, "respostas", "p2.json"), "w", encoding="utf-8") as f:
    json.dump({"faturamento_tecnologia": round(float(fat.get("Tecnologia", 0.0)), 2),
               "total_departamentos": round(float(fat.sum()), 2)}, f)
print("Tecnologia:", round(float(fat.get("Tecnologia", 0.0)), 2), "- total:", round(float(fat.sum()), 2))
