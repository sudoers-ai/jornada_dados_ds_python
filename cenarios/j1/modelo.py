# -*- coding: utf-8 -*-
"""
Chamado j1: o relatorio de faturamento de julho.

Le o relatorio do financeiro e soma o valor dos pedidos. Rode com:

    make rodar f=chamados/j1.py

O financeiro diz que julho veio alto demais. Rode, confira (make conferir c=j1)
e descubra por que. A correcao e de UMA linha.
"""
import json
import os

import pandas as pd

RAIZ = "/app"
rel = pd.read_csv(os.path.join(RAIZ, "cenarios_dados", "j1_relatorio.csv"))

# TODO: o relatorio traz TODOS os status. O faturamento conta so os aprovados.
faturamento = round(float(rel["valor"].sum()), 2)

os.makedirs(os.path.join(RAIZ, "respostas"), exist_ok=True)
with open(os.path.join(RAIZ, "respostas", "j1.json"), "w", encoding="utf-8") as f:
    json.dump({"faturamento_julho": faturamento}, f)
print("faturamento de julho:", faturamento)
