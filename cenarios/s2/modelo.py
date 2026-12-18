# -*- coding: utf-8 -*-
"""
Chamado s2: o atributo "media de valor dos pedidos anteriores" do cliente.

Rode com:

    make rodar f=chamados/s2.py

Do jeito que esta, para cada pedido ele usa a media de TODOS os pedidos do
cliente - inclusive os que vieram depois. Isso e vazamento (olhar o futuro).
Entregue a soma da media anterior certa (so os pedidos anteriores) e quantos
pedidos vazavam. Depois confira (make conferir c=s2).
"""
import json
import os

import numpy as np
import pandas as pd

RAIZ = "/app"
apr = pd.read_csv(os.path.join(RAIZ, "cenarios_dados", "s2_pedidos.csv"))
apr["data"] = pd.to_datetime(apr["data"])
apr = apr.sort_values(["id_cliente", "data", "id_pedido"]).reset_index(drop=True)

# TODO: isto usa a media de TODOS os pedidos do cliente (vaza o futuro). Troque
# pela media so dos pedidos ANTERIORES a cada um (point-in-time).
media = apr.groupby("id_cliente")["valor"].transform("mean")
cnt = apr.groupby("id_cliente").cumcount()
tem_anterior = cnt > 0
soma = round(float(media[tem_anterior].sum()), 2)
vazaram = 0

os.makedirs(os.path.join(RAIZ, "respostas"), exist_ok=True)
with open(os.path.join(RAIZ, "respostas", "s2.json"), "w", encoding="utf-8") as f:
    json.dump({"soma_media_anterior": soma, "n_pedidos_que_vazaram": int(vazaram)}, f)
print("soma media anterior:", soma, "- vazaram:", vazaram)
