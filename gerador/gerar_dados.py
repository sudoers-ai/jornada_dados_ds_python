# -*- coding: utf-8 -*-
# ==========================================================================
# Gerador do universo Liga Sudoers para a disciplina de Python.
#
# Semente fixa: os dados saem IGUAIS em qualquer maquina, para a conferencia
# ser a mesma para todos. So a biblioteca padrao do Python (nada de instalar).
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
import os
import random
from datetime import date, timedelta

SEMENTE = 42
N_CLIENTES = 500
N_PEDIDOS = 5000
DIA_INICIO = date(2026, 3, 5)
DIAS = 181                      # de 2026-03-05 a 2026-09-01

UFS = ["SP", "MG", "RJ"]
PESO_UF = [0.6, 0.25, 0.15]
CIDADES = {
    "SP": ["Sao Paulo", "Campinas", "Santos", "Barbosa das Pedras"],
    "MG": ["Belo Horizonte", "Uberlandia", "Juiz de Fora"],
    "RJ": ["Rio de Janeiro", "Niteroi", "Petropolis"],
}
CATEGORIAS = ["Eletronicos", "Vestuario", "Livros", "Alimentos", "Moveis",
              "Informatica", "Beleza", "Esportes", "Brinquedos", "Ferramentas",
              "Automotivo", "Pet"]
FORMAS = ["pix", "cartao", "boleto"]
PESO_FORMA = [0.45, 0.4, 0.15]
STATUS = ["aprovado", "cancelado", "devolvido"]
PESO_STATUS = [0.86, 0.09, 0.05]

PRENOMES = ["Ana", "Bruno", "Carla", "Diego", "Eva", "Fabio", "Gabi", "Hugo",
            "Ines", "Joao", "Kaue", "Lia", "Marco", "Nina", "Otto", "Paula",
            "Rafa", "Sara", "Tiago", "Vera", "Ravi", "Thalyra", "Manza", "Aelthar"]
SOBRENOMES = ["Souza", "Lima", "Barbosa das Pedras", "Alves", "Costa", "Dias",
              "Freitas", "Gomes", "Henriques", "Moraes", "Nunes", "Rocha"]


def escolher(rng, itens, pesos):
    return rng.choices(itens, weights=pesos, k=1)[0]


def gerar():
    rng = random.Random(SEMENTE)

    clientes = []
    for i in range(1, N_CLIENTES + 1):
        uf = escolher(rng, UFS, PESO_UF)
        cidade = rng.choice(CIDADES[uf])
        nome = "%s %s" % (rng.choice(PRENOMES), rng.choice(SOBRENOMES))
        # cadastro entre 2025-01-01 e 2026-03-04 (antes do historico de pedidos)
        dt = date(2025, 1, 1) + timedelta(days=rng.randint(0, 428))
        # ~8% dos clientes sem idade cadastrada
        idade = "" if rng.random() < 0.08 else rng.randint(18, 70)
        clientes.append({"id_cliente": i, "nome": nome, "uf": uf,
                         "cidade": cidade, "dt_cadastro": dt.isoformat(),
                         "idade": idade})

    pedidos = []
    for pid in range(1, N_PEDIDOS + 1):
        cli = rng.randint(1, N_CLIENTES)
        d = DIA_INICIO + timedelta(days=rng.randint(0, DIAS - 1))
        cat = rng.choice(CATEGORIAS)
        forma = escolher(rng, FORMAS, PESO_FORMA)
        status = escolher(rng, STATUS, PESO_STATUS)
        # valor: base por categoria + ruido, 2 casas
        base = 40 + CATEGORIAS.index(cat) * 18
        valor = round(base + rng.random() * base * 1.5, 2)
        pedidos.append({"id_pedido": pid, "id_cliente": cli,
                        "data": d.isoformat(), "categoria": cat,
                        "forma_pagamento": forma, "valor": valor,
                        "status": status})

    return clientes, pedidos


def sujar(rng, pedidos):
    """Devolve a versao suja: linhas repetidas, categoria baguncada e datas em
    dois formatos. O id_pedido continua sendo a chave (a repetida tem o mesmo)."""
    sujos = []
    for p in pedidos:
        q = dict(p)
        # categoria: caixa e espacos trocados em ~30% das linhas
        if rng.random() < 0.3:
            cat = q["categoria"]
            modo = rng.randint(0, 2)
            cat = cat.upper() if modo == 0 else (cat.lower() if modo == 1 else cat)
            q["categoria"] = "  " + cat + " " if rng.random() < 0.5 else cat
        # data: ~40% em DD/MM/AAAA, o resto em AAAA-MM-DD
        if rng.random() < 0.4:
            a, m, dia = q["data"].split("-")
            q["data"] = "%s/%s/%s" % (dia, m, a)
        sujos.append(q)
    # 120 linhas repetidas (duplicatas exatas de pedidos sorteados)
    for _ in range(120):
        sujos.append(dict(rng.choice(sujos[:N_PEDIDOS])))
    rng.shuffle(sujos)
    return sujos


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

    clientes, pedidos = gerar()
    rng = random.Random(SEMENTE + 1)
    brutos = sujar(rng, pedidos)

    escrever(os.path.join(args.saida, "clientes.csv"), clientes,
             ["id_cliente", "nome", "uf", "cidade", "dt_cadastro", "idade"])
    escrever(os.path.join(args.saida, "pedidos.csv"), pedidos,
             ["id_pedido", "id_cliente", "data", "categoria", "forma_pagamento", "valor", "status"])
    escrever(os.path.join(args.saida, "pedidos_bruto.csv"), brutos,
             ["id_pedido", "id_cliente", "data", "categoria", "forma_pagamento", "valor", "status"])

    import hashlib
    manifesto = {}
    for nome in ("clientes.csv", "pedidos.csv", "pedidos_bruto.csv"):
        with open(os.path.join(args.saida, nome), "rb") as f:
            manifesto[nome] = hashlib.sha256(f.read()).hexdigest()
    import json as _json
    with open(os.path.join(args.saida, "manifesto.json"), "w", encoding="utf-8") as f:
        _json.dump(manifesto, f, indent=2)

    print("  dados/: %d clientes, %d pedidos, %d linhas no bruto"
          % (len(clientes), len(pedidos), len(brutos)))


if __name__ == "__main__":
    main()
