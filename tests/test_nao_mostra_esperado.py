# -*- coding: utf-8 -*-
"""
A entrega destas etapas e o numero: quando ele nao bate, a conferencia mostra o
que o aluno gravou e NAO o numero certo. Roda sem Docker (a referencia e a
resposta sao de mentira, com numeros inventados).

    python tests/test_nao_mostra_esperado.py   (ou pytest)
"""
import importlib.util
import os
import sys
import types

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CERTO = {"n_pedidos": 7321, "valor_total_aprovado": 98765.43}
DADO = {"n_pedidos": 11, "valor_total_aprovado": 22.5}


def carregar_conferir():
    """liga/conferir.py com a referencia e a resposta de mentira (sem pandas)."""
    referencia = types.ModuleType("liga.referencia")
    referencia.esperado = lambda etapa: dict(CERTO)
    referencia.ARQUIVOS = {}
    referencia.TABELA = {1: None}
    dados = types.ModuleType("liga.dados")
    dados.__dict__.update(A="", C="", F="", N="", R="", V="", RAIZ=RAIZ, resposta=lambda etapa: dict(DADO))
    liga = types.ModuleType("liga")
    liga.referencia, liga.dados = referencia, dados
    falsos = {"liga": liga, "liga.referencia": referencia, "liga.dados": dados}
    antes = {nome: sys.modules.get(nome) for nome in falsos}
    sys.modules.update(falsos)
    try:
        spec = importlib.util.spec_from_file_location("conferir_de_teste", os.path.join(RAIZ, "liga", "conferir.py"))
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
    finally:
        for nome, velho in antes.items():
            if velho is None:
                sys.modules.pop(nome, None)
            else:
                sys.modules[nome] = velho
    return modulo


def test_numero_errado_nao_revela_o_certo():
    linhas, pend = carregar_conferir().examinar(1)
    texto = "\n".join(linhas)
    assert len(pend) == 2, texto
    assert "a sua resposta: 11" in texto and "a sua resposta: 22,50" in texto, texto
    for certo in ("7321", "7.321", "98765", "98.765"):
        assert certo not in texto, "a mensagem mostra o numero certo:\n" + texto


if __name__ == "__main__":
    try:
        test_numero_errado_nao_revela_o_certo()
    except AssertionError as e:
        print("❌ %s" % e)
        sys.exit(1)
    print("✅ o numero errado nao revela o certo")
