# -*- coding: utf-8 -*-
"""
Cada etapa tem a sua celula «Sua vez» sem preencher, e uma lacuna nao vira
resposta. Roda sem Docker e sem bibliotecas:

    python tests/test_sua_vez.py   (ou pytest)
"""
import contextlib
import decimal
import glob
import importlib
import importlib.util
import io
import json
import os
import re
import sys
import tempfile
from unittest import mock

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


class _Numpy:                        # um numero do NumPy: sem dimensao e com item()
    ndim = 0

    def item(self):
        return 7


class _Serie:                        # uma Series ou um Period: nao e numero nem texto
    ndim = 1


def test_resposta_de_tipo_errado_nao_apaga_as_anteriores():
    antes = dados.RESPOSTAS
    with tempfile.TemporaryDirectory() as pasta:
        dados.RESPOSTAS = os.path.join(pasta, "respostas.json")
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                dados.responder(1, {"n_pedidos": _Numpy()})
            assert dados.resposta(1) == {"n_pedidos": 7}
            for errado in (_Serie(), object(), decimal.Decimal("1.5"), [1]):
                saida = io.StringIO()
                with contextlib.redirect_stdout(saida):
                    dados.responder(2, {"media_aprovado": errado})
                assert "número ou um texto" in saida.getvalue() and "media_aprovado" in saida.getvalue()
                assert dados.resposta(1) == {"n_pedidos": 7} and dados.resposta(2) is None
            assert os.listdir(pasta) == ["respostas.json"]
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


def test_com_solucao_sem_as_celulas_falha_antes_de_mexer_em_nada():
    """make testar-com-solucao passa --com-solucao: sem a solucao no clone, sai com erro."""
    falso = mock.MagicMock()
    modulos = {nome: falso for nome in (
        "nbformat", "nbconvert", "nbconvert.preprocessors", "liga",
        "liga.conferir", "liga.dados")}
    modulos["liga.gabarito"] = None                      # import falha, como sem a solucao

    def nao_podia(*a, **k):
        raise AssertionError("seguiu em frente sem a solucao")

    spec = importlib.util.spec_from_file_location("trilha_em_teste", os.path.join(RAIZ, "tests", "testar_trilha.py"))
    with mock.patch.dict(sys.modules, modulos), mock.patch.object(sys, "argv", ["x", "--com-solucao"]):
        trilha = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(trilha)
        for nome in ("rodar", "limpar_trabalho", "reset", "executar"):
            setattr(trilha, nome, nao_podia)
        with contextlib.redirect_stdout(io.StringIO()):
            assert trilha.main() == 1
    with open(os.path.join(RAIZ, "Makefile"), encoding="utf-8") as fh:
        receita = fh.read().split("\ntestar-com-solucao:")[1].split("\n\n")[0]
    assert "--com-solucao" in receita


def test_nao_manda_desfazer_a_pasta_dos_notebooks():
    """O checkout da pasta inteira apagaria o codigo do aluno."""
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in {".git", "__pycache__", "saida", "tests"}]
        for nome in nomes:
            if nome.endswith((".py", ".md", ".sh")):
                with open(os.path.join(raiz, nome), encoding="utf-8", errors="replace") as fh:
                    assert not re.search(r"git (checkout|restore)( --)? notebooks/?(?![\w%/.])", fh.read()), nome


if __name__ == "__main__":
    falhas = 0
    for nome, teste in sorted(globals().items()):
        if not nome.startswith("test_"):
            continue
        try:
            teste()
            print("✅ %s" % nome)
        except Exception as e:                    # noqa: BLE001
            falhas += 1
            print("❌ %s: %s" % (nome, str(e)[:600]))
    print("%d falha(s)" % falhas)
    sys.exit(1 if falhas else 0)
