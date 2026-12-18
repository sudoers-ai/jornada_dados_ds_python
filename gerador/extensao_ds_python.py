# -*- coding: utf-8 -*-
"""
Extensao do universo Liga Sudoers para a disciplina de Python para Ciencia de
Dados (ds_python).

O momento (universo v1, semente 42) entrega pessoas, produtos e pedidos. Esta
disciplina trabalha com uma VISAO ACHATADA de pedidos (uma categoria e um valor
por pedido) e com colunas que so existem aqui: a forma de pagamento e o status
(aprovado / cancelado / devolvido). Nada disso altera o momento: e tudo derivado
dele, de forma deterministica, com semente propria (derivada de 42 e do nome da
disciplina).

Entrega tres tabelas, no mesmo contrato de colunas de sempre:

    clientes          id_cliente, nome, uf, cidade, dt_cadastro, idade
    pedidos           id_pedido, id_cliente, data, categoria, forma_pagamento,
                      valor, status                       (os 5000 pedidos LIMPOS)
    pedidos_bruto     os mesmos pedidos, mas SUJOS: linhas repetidas, categoria
                      com caixa e espacos trocados e datas em dois formatos.
                      E o material da etapa de limpeza (a extensao "sujeira").
"""
from __future__ import annotations

import random
from datetime import date

# semente propria: derivada da semente do universo (42) e do nome da disciplina
SEMENTE_EXTENSAO = 42 * 1000 + 101

HOJE = date(2026, 9, 1)            # o "hoje" fixo do universo v1

FORMAS = ["pix", "cartao", "boleto"]
PESO_FORMA = [0.45, 0.40, 0.15]
STATUS = ["aprovado", "cancelado", "devolvido"]
PESO_STATUS = [0.86, 0.09, 0.05]

TAXA_SEM_IDADE = 0.08             # ~8% dos clientes sem idade cadastrada
N_DUPLICATAS = 120                # linhas repetidas no bruto
TAXA_CATEGORIA_SUJA = 0.30        # ~30% das linhas com a categoria baguncada
TAXA_DATA_BR = 0.40               # ~40% das linhas com a data em DD/MM/AAAA


def _idade(dt_nasc_iso: str) -> int:
    n = date.fromisoformat(dt_nasc_iso)
    return HOJE.year - n.year - ((HOJE.month, HOJE.day) < (n.month, n.day))


def _categoria_dominante(itens) -> str:
    """A categoria do item de maior valor no pedido (empate: menor id_produto)."""
    melhor = max(itens, key=lambda it: (it["valor_total"], -it["id_produto"]))
    return melhor["categoria"]


def estender(u):
    """Recebe o Universo canonico e devolve (clientes, pedidos, pedidos_bruto)."""
    rng = random.Random(SEMENTE_EXTENSAO)

    # ------------------------------------------------------------- clientes
    clientes = []
    for p in sorted(u.pessoas, key=lambda x: x["id"]):
        idade = "" if rng.random() < TAXA_SEM_IDADE else _idade(p["dt_nasc"])
        clientes.append({
            "id_cliente": p["id"],
            "nome": p["nome"],
            "uf": p["uf"],
            "cidade": p["cidade"],
            "dt_cadastro": p["created_at"][:10],
            "idade": idade,
        })

    # --------------------------------------------------------------- pedidos
    pedidos = []
    for ped in sorted(u.pedidos, key=lambda x: x["id"]):
        categoria = _categoria_dominante(ped["itens"])
        forma = rng.choices(FORMAS, weights=PESO_FORMA, k=1)[0]
        status = rng.choices(STATUS, weights=PESO_STATUS, k=1)[0]
        pedidos.append({
            "id_pedido": ped["id"],
            "id_cliente": ped["id_pessoa"],
            "data": ped["dt_venda"][:10],
            "categoria": categoria,
            "forma_pagamento": forma,
            "valor": round(float(ped["valor_total"]), 2),
            "status": status,
        })

    pedidos_bruto = _sujar(rng, pedidos)
    return clientes, pedidos, pedidos_bruto


def _sujar(rng, pedidos):
    """A versao suja: categoria com caixa e espacos trocados, datas em dois
    formatos e linhas repetidas. O id_pedido continua sendo a chave (a linha
    repetida tem o mesmo id)."""
    sujos = []
    for p in pedidos:
        q = dict(p)
        if rng.random() < TAXA_CATEGORIA_SUJA:
            cat = q["categoria"]
            modo = rng.randint(0, 2)
            cat = cat.upper() if modo == 0 else (cat.lower() if modo == 1 else cat)
            q["categoria"] = "  " + cat + " " if rng.random() < 0.5 else cat
        if rng.random() < TAXA_DATA_BR:
            a, m, dia = q["data"].split("-")
            q["data"] = "%s/%s/%s" % (dia, m, a)
        sujos.append(q)
    for _ in range(N_DUPLICATAS):
        sujos.append(dict(rng.choice(sujos[:len(pedidos)])))
    rng.shuffle(sujos)
    return sujos
