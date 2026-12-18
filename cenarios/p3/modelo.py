# -*- coding: utf-8 -*-
"""
Chamado p3: o ticket medio geral (valor medio por pedido aprovado).

Rode com:

    make rodar f=chamados/p3.py

A diretoria apresentou um ticket medio diferente do seu. Rode, confira
(make conferir c=p3) e entregue o ticket medio geral certo e, tambem, o numero
que a diretoria achou (a media das medias por categoria), para explicar a
diferenca.
"""
import json
import os

import pandas as pd

RAIZ = "/app"
apr = pd.read_csv(os.path.join(RAIZ, "cenarios_dados", "p3_pedidos.csv"))

# TODO: preencha os dois numeros.
#  - ticket_medio_geral: a media sobre TODOS os pedidos
#  - ticket_medio_por_categoria_media: a media das medias por categoria (o da diretoria)
ticket_medio_geral = round(float(apr["valor"].mean()), 2)
ticket_medio_por_categoria_media = round(float(apr["valor"].mean()), 2)

os.makedirs(os.path.join(RAIZ, "respostas"), exist_ok=True)
with open(os.path.join(RAIZ, "respostas", "p3.json"), "w", encoding="utf-8") as f:
    json.dump({"ticket_medio_geral": ticket_medio_geral,
               "ticket_medio_por_categoria_media": ticket_medio_por_categoria_media}, f)
print("geral:", ticket_medio_geral, "- diretoria:", ticket_medio_por_categoria_media)
