# -*- coding: utf-8 -*-
"""
A entrega destas etapas e o numero (ou o mes): quando nao bate, a conferencia
mostra o que o aluno gravou e NAO o certo, e a amostra da secao "A prova" dos
roteiros tambem nao. Roda sem Docker (a referencia e a resposta sao de mentira,
com numeros inventados).

    python tests/test_nao_mostra_esperado.py   (ou pytest)
"""
import contextlib
import glob
import importlib.util
import io
import os
import re
import sys
import types

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CERTO = {"n_pedidos": 7321, "valor_total_aprovado": 98765.43}
DADO = {"n_pedidos": 11, "valor_total_aprovado": 22.5}


def carregar(arquivo, falsos):
    """Um modulo de liga/ com os vizinhos de mentira."""
    antes = {nome: sys.modules.get(nome) for nome in falsos}
    sys.modules.update(falsos)
    try:
        spec = importlib.util.spec_from_file_location("de_teste_" + arquivo, os.path.join(RAIZ, "liga", arquivo + ".py"))
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
    finally:
        for nome, velho in antes.items():
            if velho is None:
                sys.modules.pop(nome, None)
            else:
                sys.modules[nome] = velho
    return modulo


def _liga(**modulos):
    liga = types.ModuleType("liga")
    liga.__dict__.update(modulos)
    falsos = {"liga." + nome: m for nome, m in modulos.items()}
    falsos["liga"] = liga
    return falsos


def _modulo(nome, **conteudo):
    m = types.ModuleType("liga." + nome)
    m.__dict__.update(conteudo)
    return m


def _dados(**extra):
    return _modulo("dados", A="", C="", F="", N="", R="", V="", RAIZ=RAIZ, **extra)


def carregar_conferir(certo=CERTO, dado=DADO):
    """liga/conferir.py com a referencia e a resposta de mentira (sem pandas)."""
    referencia = _modulo("referencia", esperado=lambda etapa: dict(certo), ARQUIVOS={}, TABELA={1: None})
    return carregar("conferir", _liga(referencia=referencia, dados=_dados(resposta=lambda etapa: dict(dado))))


def examinar(certo, dado, etapa=1):
    linhas, pend = carregar_conferir(certo, dado).examinar(etapa)
    return "\n".join(linhas), pend


def test_numero_errado_nao_revela_o_certo():
    linhas, pend = carregar_conferir().examinar(1)
    texto = "\n".join(linhas)
    assert len(pend) == 2, texto
    assert "a sua resposta: 11" in texto and "a sua resposta: 22,50" in texto, texto
    for certo in ("7321", "7.321", "98765", "98.765"):
        assert certo not in texto, "a mensagem mostra o numero certo:\n" + texto


def test_mes_errado_nao_revela_o_certo():
    texto, pend = examinar({"mes_maior_faturamento": "1999-07"}, {"mes_maior_faturamento": "1999-01"})
    assert len(pend) == 1 and "a sua resposta: 1999-01" in texto, texto
    assert "1999-07" not in texto, "a mensagem mostra o mes certo:\n" + texto


def test_numero_certo_gravado_como_texto_so_explica():
    for escrito in ("98765.43", "98765,43", "98.765,43", "R$ 98.765,43"):
        texto, pend = examinar({"valor_total_aprovado": 98765.43}, {"valor_total_aprovado": escrito})
        assert len(pend) == 1, "texto nao pode aprovar:\n" + texto
        assert "gravado como texto" in texto, "%r: falta a explicacao:\n%s" % (escrito, texto)
    texto, pend = examinar({"n_pedidos": 7321}, {"n_pedidos": "7.321"})
    assert len(pend) == 1 and "gravado como texto" in texto, texto


def test_texto_errado_ou_numero_errado_nao_ganha_a_explicacao():
    for dado in ("11", "abc", "", 11, None):
        texto, pend = examinar({"n_pedidos": 7321}, {"n_pedidos": dado})
        assert len(pend) == 1 and "gravado como texto" not in texto, "%r:\n%s" % (dado, texto)


def test_contagem_e_media_erradas_ganham_dica_sem_numero():
    for etapa, campo, certo, dado in ((1, "n_pedidos", 7321, 11), (2, "media_aprovado", 98765.43, 22.5)):
        texto, pend = examinar({campo: certo}, {campo: dado}, etapa)
        dicas = [l for l in texto.splitlines() if "dica:" in l]
        assert len(pend) == 1 and len(dicas) == 1, "%s: falta a dica:\n%s" % (campo, texto)
        assert not re.search(r"\d", dicas[0]), "%s: a dica traz numero: %s" % (campo, dicas[0])


def test_mes_errado_diz_o_formato():
    texto, pend = examinar({"mes_maior_faturamento": "1999-07"}, {"mes_maior_faturamento": "07/1999"}, 5)
    assert len(pend) == 1 and "«AAAA-MM»" in texto and "1999-07" not in texto, texto


def test_o_formato_do_mes_esta_no_roteiro_e_no_notebook():
    for partes in (("trilha", "05_visualizar", "README.md"), ("scripts", "notebooks", "05_visualizar.txt"),
                   ("notebooks", "05_visualizar.ipynb")):
        with open(os.path.join(RAIZ, *partes), encoding="utf-8") as fh:
            assert "«AAAA-MM»" in fh.read(), "%s: nao diz o formato do mes" % "/".join(partes)


# campos em que o que aparece na amostra e a pergunta, e nao a resposta
DADOS_NA_PERGUNTA = {"pedido"}
# totais "brutos" citados na prosa dos roteiros: nao sao resposta de etapa nenhuma
VALORES_QUE_NAO_SAO_RESPOSTA = {"95.192.779,05", "19.038,56"}


def test_roteiros_nao_trazem_a_resposta():
    roteiros = sorted(glob.glob(os.path.join(RAIZ, "trilha", "*", "README.md")))
    assert len(roteiros) == 8, roteiros
    problemas = []
    for caminho in roteiros:
        with open(caminho, encoding="utf-8") as fh:
            texto = fh.read()
        nome = os.path.relpath(caminho, RAIZ)
        # titulos de video ("Python (1,14)") nao sao valores
        texto = re.sub(r"<!-- videos:inicio -->.*?<!-- videos:fim -->", "", texto, flags=re.S)
        for rotulo, valor in re.findall(r"^  ✅ ([^:\n]+): (.+?)[ \t]*$", texto, re.M):
            if rotulo not in DADOS_NA_PERGUNTA and valor != "...":
                problemas.append("%s: a amostra mostra o resultado de '%s'" % (nome, rotulo))
        for valor in re.findall(r"\d{1,3}(?:\.\d{3})*,\d{2}", texto):
            if valor not in VALORES_QUE_NAO_SAO_RESPOSTA:
                problemas.append("%s: a prosa traz um valor de resposta" % nome)
    assert not problemas, "\n".join(problemas)


def test_a_ultima_linha_da_etapa_reprovada_nao_e_o_travou():
    """O app mostra a ultima linha da conferencia: ela tem de ser o que falta."""
    conferir = _modulo("conferir", PASTA={1: "trilha/01"}, TITULO={1: "x"}, conferiu=lambda n: False,
                       examinar=lambda n: (["  item que falta"], ["item"]))
    referencia = _modulo("referencia")
    trilha = carregar("trilha", _liga(referencia=referencia, conferir=conferir, dados=_dados()))
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        codigo = trilha.cmd_conferir(1, {})
    linhas = [l.strip() for l in saida.getvalue().splitlines() if l.strip()]
    assert codigo == 1 and "Travou?" in saida.getvalue(), saida.getvalue()
    assert "Travou?" not in linhas[-1] and "a corrigir" in linhas[-1], linhas[-1]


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
