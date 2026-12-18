# -*- coding: utf-8 -*-
"""Grava a resposta pronta de uma etapa (e cria os arquivos que ela pede):

    make gabarito e=3

Serve para destravar: aplica a resposta certa e, nas etapas que pedem um
arquivo (um grafico, um modulo, um teste), cria tambem esse arquivo.
"""
import os
import sys

from liga import referencia
from liga.conferir import conferiu
from liga.dados import C, F, RAIZ, V, responder

GABARITO = os.path.join(RAIZ, "gerador", "solucao")


def _escrever(rel, conteudo):
    destino = os.path.join(RAIZ, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(conteudo)


def _graficos():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from liga.dados import pedidos
    apr = pedidos()
    apr = apr[apr["status"] == "aprovado"].copy()
    apr["mes"] = apr["data"].dt.strftime("%Y-%m")
    fm = apr.groupby("mes")["valor"].sum()
    os.makedirs(os.path.join(RAIZ, "respostas"), exist_ok=True)
    fig, ax = plt.subplots()
    fm.plot(kind="bar", ax=ax)
    ax.set_title("Faturamento mensal (aprovados)")
    fig.tight_layout()
    fig.savefig(os.path.join(RAIZ, "respostas", "faturamento_mensal.png"))
    plt.close(fig)
    fc = apr.groupby("categoria")["valor"].sum().sort_values()
    fig, ax = plt.subplots()
    fc.plot(kind="barh", ax=ax)
    ax.set_title("Faturamento por categoria (aprovados)")
    fig.tight_layout()
    fig.savefig(os.path.join(RAIZ, "respostas", "vendas_por_categoria.png"))
    plt.close(fig)


ANALISE_PY = '''# -*- coding: utf-8 -*-
"""Funcoes reutilizaveis da analise. A mesma funcao serve ao notebook e ao teste."""


def receita_por_mes(pedidos):
    """Receita (valor) dos pedidos APROVADOS, somada por mes (AAAA-MM)."""
    apr = pedidos[pedidos["status"] == "aprovado"].copy()
    apr["mes"] = apr["data"].dt.strftime("%Y-%m")
    return apr.groupby("mes")["valor"].sum().round(2)
'''

SUGESTAO_PY = '''# -*- coding: utf-8 -*-
"""Trecho sugerido por um assistente de IA, ja CORRIGIDO.

O defeito original: filtrava status != "cancelado", deixando os devolvidos
entrarem na conta. O ticket medio e dos pedidos APROVADOS.
"""


def ticket_medio(pedidos):
    aprovados = pedidos[pedidos["status"] == "aprovado"]
    return round(float(aprovados["valor"].mean()), 2)
'''

TESTE_PY = '''# -*- coding: utf-8 -*-
"""Teste que pega o defeito: um devolvido caro nao pode entrar no ticket medio."""
import pandas as pd

from analise.sugestao_ia import ticket_medio


def _amostra():
    return pd.DataFrame([
        {"valor": 100.0, "status": "aprovado"},
        {"valor": 200.0, "status": "aprovado"},
        {"valor": 9000.0, "status": "devolvido"},
        {"valor": 50.0, "status": "cancelado"},
    ])


def test_ignora_devolvidos_e_cancelados():
    # so os dois aprovados contam: (100 + 200) / 2 = 150
    assert ticket_medio(_amostra()) == 150.0
'''


def aplicar(etapa):
    if etapa not in referencia.TABELA:
        print("uso: make gabarito e=N   (N de 1 a 8)")
        return False
    if etapa == 5:
        _graficos()
    if etapa == 7:
        _escrever("analise/__init__.py", "")
        _escrever("analise/analise.py", ANALISE_PY)
    if etapa == 8:
        _escrever("analise/__init__.py", "")
        _escrever("analise/sugestao_ia.py", SUGESTAO_PY)
        _escrever("analise/teste_sugestao_ia.py", TESTE_PY)
    responder(etapa, referencia.esperado(etapa))
    print("%s✅ Resposta da etapa %d gravada a partir do gabarito.%s" % (V, etapa, F))
    return conferiu(etapa, silencioso=False)


def main():
    etapa = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 0
    return 0 if aplicar(etapa) else 1


if __name__ == "__main__":
    raise SystemExit(main())
