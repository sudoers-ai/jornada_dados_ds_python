# -*- coding: utf-8 -*-
# ==========================================================================
# Gerador dos dados da disciplina de Python para Ciencia de Dados.
#
# A partir da familia 2027.1, os dados NAO sao mais inventados aqui: eles vem
# do MOMENTO da Liga Sudoers (universo v1, semente 42), o MESMO universo de
# todas as disciplinas. Assim, cliente 1 e o MESMO cliente aqui, no curso de
# Modelagem e no de Machine Learning.
#
#   - liga_sudoers_gen.py   o gerador canonico (copia fiel, md5 c3dfeabc...).
#                           Entrega pessoas, produtos e pedidos.
#   - extensao_ds_python.py  le o universo e monta a VISAO desta disciplina:
#                           uma categoria e um valor por pedido, a forma de
#                           pagamento, o status e a versao suja (a extensao
#                           "sujeira"). Nao altera nenhuma linha do universo.
#
# Semente fixa: os dados saem IGUAIS em qualquer maquina, para a conferencia
# ser a mesma para todos.
#
# Gera tres arquivos em dados/:
#   clientes.csv        500 clientes (id, nome, uf, cidade, dt_cadastro, idade)
#   pedidos.csv         5000 pedidos LIMPOS (a "verdade")
#   pedidos_bruto.csv   os mesmos pedidos, mas sujos: linhas repetidas,
#                       categoria com caixa e espacos trocados e datas em
#                       dois formatos. E o material da etapa de limpeza.
#
#   python gerador/gerar_dados.py --saida dados
# ==========================================================================
import argparse
import csv
import hashlib
import json
import os
import sys

_AQUI = os.path.dirname(os.path.abspath(__file__))
if _AQUI not in sys.path:
    sys.path.insert(0, _AQUI)

from liga_sudoers_gen import gerar_universo         # noqa: E402
from extensao_ds_python import estender             # noqa: E402

MOMENTO = "v1-padrao-2026-09"


def escrever(caminho, linhas, campos):
    with open(caminho, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida", default="dados")
    args = ap.parse_args()
    os.makedirs(args.saida, exist_ok=True)

    universo = gerar_universo()                      # semente 42, 500 / 200 / 5000
    clientes, pedidos, brutos = estender(universo)

    escrever(os.path.join(args.saida, "clientes.csv"), clientes,
             ["id_cliente", "nome", "uf", "cidade", "dt_cadastro", "idade"])
    escrever(os.path.join(args.saida, "pedidos.csv"), pedidos,
             ["id_pedido", "id_cliente", "data", "categoria", "forma_pagamento", "valor", "status"])
    escrever(os.path.join(args.saida, "pedidos_bruto.csv"), brutos,
             ["id_pedido", "id_cliente", "data", "categoria", "forma_pagamento", "valor", "status"])

    manifesto = {}
    for nome in ("clientes.csv", "pedidos.csv", "pedidos_bruto.csv"):
        with open(os.path.join(args.saida, nome), "rb") as f:
            manifesto[nome] = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(args.saida, "manifesto.json"), "w", encoding="utf-8") as f:
        json.dump(manifesto, f, indent=2)

    # o momento instalado fica num arquivo a parte (o manifesto.json so tem os
    # hashes dos tres CSV; o conferir dos chamados itera as chaves dele)
    with open(os.path.join(args.saida, "MOMENTO.json"), "w", encoding="utf-8") as f:
        json.dump({"momento": MOMENTO}, f, indent=2)

    print("  dados/ (momento %s): %d clientes, %d pedidos, %d linhas no bruto"
          % (MOMENTO, len(clientes), len(pedidos), len(brutos)))


if __name__ == "__main__":
    main()
