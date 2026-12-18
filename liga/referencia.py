# -*- coding: utf-8 -*-
"""
A referencia: o valor CERTO de cada etapa, calculado a partir dos dados limpos
(dados/pedidos.csv e dados/clientes.csv). Como os dados saem iguais em qualquer
maquina (gerador com semente fixa), a referencia e a mesma para todos, e a
conferencia e por numeros exatos.

Este modulo nao sabe o que o aluno gravou: so diz qual e a resposta certa.
"""
from liga.dados import pedidos, clientes


def _aprovados(ped):
    return ped[ped["status"] == "aprovado"]


def e1():
    ped = pedidos()
    apr = _aprovados(ped)
    return {"n_pedidos": int(len(ped)),
            "valor_total_aprovado": round(float(apr["valor"].sum()), 2)}


def e2():
    apr = _aprovados(pedidos())
    return {"media_aprovado": round(float(apr["valor"].mean()), 2),
            "desvio_aprovado": round(float(apr["valor"].std(ddof=0)), 2)}


def e3():
    ped = pedidos()
    cli = clientes()
    apr = _aprovados(ped).merge(cli[["id_cliente", "uf"]], on="id_cliente", how="left")
    fat = apr.groupby("uf")["valor"].sum()
    return {"faturamento_sp": round(float(fat.get("SP", 0.0)), 2),
            "clientes_mg": int((cli["uf"] == "MG").sum())}


def e4():
    apr = _aprovados(pedidos())
    fe = apr[apr["categoria"] == "Eletronicos"]["valor"].sum()
    return {"n_sem_duplicatas": int(len(pedidos())),
            "faturamento_eletronicos": round(float(fe), 2)}


def _faturamento_mensal():
    apr = _aprovados(pedidos()).copy()
    apr["mes"] = apr["data"].dt.strftime("%Y-%m")
    return apr.groupby("mes")["valor"].sum()


def e5():
    fm = _faturamento_mensal()
    mes = str(fm.idxmax())
    return {"mes_maior_faturamento": mes,
            "faturamento_do_mes": round(float(fm.max()), 2)}


ID_ALVO = 3667


def e6():
    """Atributo point-in-time: quantos pedidos o cliente do pedido ID_ALVO ja
    tinha feito ANTES da data deste pedido (sem contar este nem os futuros)."""
    ped = pedidos()
    alvo = ped[ped["id_pedido"] == ID_ALVO].iloc[0]
    mesmo = ped[(ped["id_cliente"] == alvo["id_cliente"]) & (ped["data"] < alvo["data"])]
    return {"id_pedido": int(ID_ALVO), "qtd_pedidos_anteriores": int(len(mesmo))}


def e7():
    fm = _faturamento_mensal()
    return {"receita_julho": round(float(fm.get("2026-07", 0.0)), 2)}


def e8():
    apr = _aprovados(pedidos())
    return {"ticket_medio_honesto": round(float(apr["valor"].mean()), 2)}


TABELA = {1: e1, 2: e2, 3: e3, 4: e4, 5: e5, 6: e6, 7: e7, 8: e8}

# arquivos que a etapa precisa deixar, alem da resposta gravada
ARQUIVOS = {
    5: ["respostas/faturamento_mensal.png", "respostas/vendas_por_categoria.png"],
    7: ["analise/analise.py"],
    8: ["analise/sugestao_ia.py", "analise/teste_sugestao_ia.py"],
}


def esperado(etapa):
    return TABELA[etapa]()
