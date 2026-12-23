# -*- coding: utf-8 -*-
"""
Cada etapa tem a sua celula «Sua vez» sem preencher, e uma lacuna nao vira
resposta. Roda sem Docker e sem bibliotecas:

    python tests/test_sua_vez.py   (ou pytest)
"""
import contextlib
import glob
import importlib
import io
import json
import os
import re
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import dados                           # noqa: E402

conferir = importlib.import_module("liga.conferir")   # liga.conferir tambem e uma funcao

MARCA = "# Sua vez"


def lacunas(n):
    caminho, = glob.glob(os.path.join(RAIZ, "notebooks", "%02d_*.ipynb" % n))
    with open(caminho, encoding="utf-8") as fh:
        fontes = ["".join(c["source"]) for c in json.load(fh)["cells"] if c["cell_type"] == "code"]
    return [f for f in fontes if f.startswith(MARCA)]


def test_toda_etapa_vem_sem_preencher():
    for n in range(1, 9):
        celulas = lacunas(n)
        assert celulas, "etapa %d sem celula «Sua vez»" % n
        resposta = celulas[-1]
        assert "responder(%d," % n in resposta, "etapa %d: a «Sua vez» nao grava a resposta" % n
        campos = re.findall(r'"(\w+)":', resposta.split("responder(%d," % n)[1])
        campos = [c for c in campos if c != "id_pedido"]      # o pedido esta na pergunta
        assert campos, "etapa %d: nenhum campo na resposta" % n
        for campo in campos:
            assert re.search(r"^%s = None\b" % campo, resposta, re.M), \
                "etapa %d: o campo %s ja vem preenchido" % (n, campo)


def test_o_codigo_da_ia_vem_com_o_defeito():
    correcao, _ = lacunas(8)
    assert 'pedidos["status"] != "cancelado"' in correcao


def test_lacuna_nao_grava_e_nao_apaga_o_que_ja_estava():
    antes = dados.RESPOSTAS
    with tempfile.TemporaryDirectory() as pasta:
        dados.RESPOSTAS = os.path.join(pasta, "respostas.json")
        try:
            saida = io.StringIO()
            with contextlib.redirect_stdout(saida):
                dados.responder(1, {"n_pedidos": None, "valor_total_aprovado": None})
            assert dados.resposta(1) is None and "n_pedidos" in saida.getvalue()
            with contextlib.redirect_stdout(io.StringIO()):
                dados.responder(1, {"n_pedidos": 3, "valor_total_aprovado": 1.5})
                dados.responder(1, {"n_pedidos": None, "valor_total_aprovado": 1.5})
            assert dados.resposta(1) == {"n_pedidos": 3, "valor_total_aprovado": 1.5}
        finally:
            dados.RESPOSTAS = antes


def test_etapa_sem_resposta_diz_o_notebook():
    antes_resposta, antes_esperado = conferir.resposta, conferir.referencia.esperado
    conferir.resposta = lambda n: None
    conferir.referencia.esperado = lambda n: {}
    try:
        for n in range(1, 9):
            linhas, pend = conferir.examinar(n)
            texto = "\n".join(linhas)
            assert pend, "etapa %d passou sem resposta" % n
            assert "«Sua vez»" in texto and "notebooks/%02d_" % n in texto, texto
    finally:
        conferir.resposta, conferir.referencia.esperado = antes_resposta, antes_esperado


if __name__ == "__main__":
    falhas = 0
    for nome, teste in sorted(globals().items()):
        if not nome.startswith("test_"):
            continue
        try:
            teste()
            print("✅ %s" % nome)
        except AssertionError as e:
            falhas += 1
            print("❌ %s: %s" % (nome, str(e)[:600]))
    print("%d falha(s)" % falhas)
    sys.exit(1 if falhas else 0)
