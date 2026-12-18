# -*- coding: utf-8 -*-
"""
Chamado p1: a posicao de cada pedido pelo valor (quantos pedidos tiveram valor
MAIOR que o dele). Rode com:

    make rodar f=chamados/p1.py

Com o historico inteiro, este script demora MUITO: ele tem um laco dentro de
outro. O numero tem que sair igual, mas rodar em segundos. Rode, confira
(make conferir c=p1) e vetorize a conta.
"""
import json
import os
import time

import pandas as pd

RAIZ = "/app"
ped = pd.read_csv(os.path.join(RAIZ, "cenarios_dados", "p1_pedidos.csv"))
valores = ped["valor"].tolist()

# TODO: isto e O(n^2) - um laco dentro de outro. Em milhares de pedidos, demora.
# A conta e a mesma; o que pesa e varrer tudo de novo para cada pedido.
inicio = time.perf_counter()
soma = 0
for vi in valores:
    for vj in valores:
        if vj > vi:
            soma += 1
segundos = time.perf_counter() - inicio

os.makedirs(os.path.join(RAIZ, "respostas"), exist_ok=True)
with open(os.path.join(RAIZ, "respostas", "p1.json"), "w", encoding="utf-8") as f:
    json.dump({"soma_posicoes": int(soma), "segundos": round(segundos, 3)}, f)
print("soma das posicoes:", soma, "- tempo:", round(segundos, 1), "s")
