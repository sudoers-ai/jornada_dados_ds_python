# -*- coding: utf-8 -*-
"""
Os dados da Liga, lidos dos CSV em dados/, e o lugar onde voce grava as suas
respostas. Nos notebooks:

    from liga import pedidos, clientes, pedidos_bruto, responder, conferir, progresso

    pedidos()        -> DataFrame com os 5000 pedidos limpos
    clientes()       -> DataFrame com os 500 clientes
    pedidos_bruto()  -> DataFrame com os pedidos SUJOS (etapa 4)
    responder(3, {"faturamento_sp": ...})  -> grava a sua resposta da etapa 3
    conferir(3)      -> confere a etapa 3
    progresso()      -> o seu placar na trilha
"""
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "dados")
RESPOSTAS = os.path.join(RAIZ, "respostas", "respostas.json")

V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"


def _csv(nome):
    import pandas as pd
    caminho = os.path.join(DADOS, nome)
    if not os.path.isfile(caminho):
        raise FileNotFoundError(
            "nao achei dados/%s. Suba o ambiente com 'make subir' (ele gera os dados)." % nome)
    return pd.read_csv(caminho)


def pedidos():
    """Os 5000 pedidos limpos: id_pedido, id_cliente, data, categoria,
    forma_pagamento, valor, status."""
    df = _csv("pedidos.csv")
    import pandas as pd
    df["data"] = pd.to_datetime(df["data"])
    return df


def clientes():
    """Os 500 clientes: id_cliente, nome, uf, cidade, dt_cadastro, idade
    (a idade vem vazia para alguns)."""
    return _csv("clientes.csv")


def pedidos_bruto():
    """Os pedidos como chegaram do sistema: linhas repetidas, categoria com
    caixa e espacos trocados e datas em dois formatos. O material da etapa 4."""
    return _csv("pedidos_bruto.csv")


# ------------------------------------------------------------------ respostas
def _ler_respostas():
    try:
        with open(RESPOSTAS, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def responder(etapa, valor):
    """Grava a SUA resposta de uma etapa (so voce grava isto; a conferencia le).

    Com um campo ainda em None, nada e gravado: o que voce ja tinha fica como estava."""
    faltam = [k for k, v in valor.items() if v is None]
    if faltam:
        print("⬜ Falta preencher na célula «Sua vez»: %s. Nada foi gravado." % ", ".join(faltam))
        return
    tudo = _ler_respostas()
    tudo[str(etapa)] = valor
    os.makedirs(os.path.dirname(RESPOSTAS), exist_ok=True)
    with open(RESPOSTAS, "w", encoding="utf-8") as f:
        # numeros do NumPy e do pandas viram numero comum
        json.dump(tudo, f, ensure_ascii=False, indent=2, default=lambda o: o.item())
        f.write("\n")
    print("%s✅ Resposta da etapa %s gravada.%s Confira com: make conferir e=%s"
          % (V, etapa, F, etapa))


def resposta(etapa):
    return _ler_respostas().get(str(etapa))
