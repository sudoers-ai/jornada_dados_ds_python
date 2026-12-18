# -*- coding: utf-8 -*-
"""
Chamado s1: a taxa de aprovacao dos pedidos.

A sugestao da IA esta em cenarios_dados/s1_sugestao_ia.py. Ela roda, mas o numero
parece alto demais. Rode com:

    make rodar f=chamados/s1.py

Teste a funcao da IA com um caso pequeno que voce saiba a resposta, ache o
defeito, e entregue: a taxa certa, a taxa que a IA devolve e a diferenca (em
pontos percentuais). Depois confira (make conferir c=s1).
"""
import json
import os

import pandas as pd

RAIZ = "/app"
ped = pd.read_csv(os.path.join(RAIZ, "cenarios_dados", "s1_pedidos.csv"))

# TODO: a funcao da IA divide os aprovados por (total - devolvidos). A taxa certa
# divide pelo TOTAL. Calcule as duas e a diferenca em pontos percentuais.
aprovados = (ped["status"] == "aprovado").sum()
taxa = round(aprovados / len(ped), 4)
taxa_ia = round(aprovados / len(ped), 4)
dif = round((taxa_ia - taxa) * 100, 2)

os.makedirs(os.path.join(RAIZ, "respostas"), exist_ok=True)
with open(os.path.join(RAIZ, "respostas", "s1.json"), "w", encoding="utf-8") as f:
    json.dump({"taxa_aprovacao": taxa, "taxa_do_codigo_ia": taxa_ia,
               "diferenca_pontos_percentuais": dif}, f)
print("taxa:", taxa, "- IA:", taxa_ia, "- dif (p.p.):", dif)
