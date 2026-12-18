# -*- coding: utf-8 -*-
"""
Chamado j2: a lista de clientes VIP (12 ou mais pedidos aprovados).

Le o arquivo de pedidos e conta quantos pedidos cada cliente fez. Rode com:

    make rodar f=chamados/j2.py

A lista saiu com gente demais. Rode, confira (make conferir c=j2) e descubra
por que a contagem infla.
"""
import json
import os

import pandas as pd

RAIZ = "/app"
MINIMO = 12
ped = pd.read_csv(os.path.join(RAIZ, "cenarios_dados", "j2_pedidos.csv"))

# TODO: o arquivo tem linhas repetidas (o mesmo id_pedido aparece mais de uma vez).
por_cliente = ped.groupby("id_cliente")["id_pedido"].count()
vip = por_cliente[por_cliente >= MINIMO]
n_vip = int(len(vip))

os.makedirs(os.path.join(RAIZ, "respostas"), exist_ok=True)
with open(os.path.join(RAIZ, "respostas", "j2.json"), "w", encoding="utf-8") as f:
    json.dump({"n_vip": n_vip}, f)
print("clientes VIP:", n_vip)
