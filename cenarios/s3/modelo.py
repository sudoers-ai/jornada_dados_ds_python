# -*- coding: utf-8 -*-
"""
Chamado s3: o faturamento dos pedidos aprovados.

Rode com:

    make rodar f=chamados/s3.py

O arquivo tem sujeira: linhas repetidas, valores negativos e linhas que nao
estao aprovadas. Do jeito que esta, a soma pega tudo e o numero infla. Ponha as
guardas, diga quantas linhas barrou e de quanto o dado ruim inflava o total.
Depois confira (make conferir c=s3).
"""
import json
import os

import pandas as pd

RAIZ = "/app"
ped = pd.read_csv(os.path.join(RAIZ, "cenarios_dados", "s3_pedidos.csv"))

# TODO: some so o que e valido - aprovado, valor > 0 e sem id_pedido repetido.
faturamento_limpo = round(float(ped["valor"].sum()), 2)
n_rejeitados = 0
inflacao = 0.0

os.makedirs(os.path.join(RAIZ, "respostas"), exist_ok=True)
with open(os.path.join(RAIZ, "respostas", "s3.json"), "w", encoding="utf-8") as f:
    json.dump({"faturamento_limpo": faturamento_limpo, "n_rejeitados": int(n_rejeitados),
               "inflacao": inflacao}, f)
print("limpo:", faturamento_limpo, "- rejeitados:", n_rejeitados, "- inflacao:", inflacao)
