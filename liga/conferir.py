# -*- coding: utf-8 -*-
"""
A prova de cada etapa: compara a SUA resposta (respostas/respostas.json, gravada
por voce com responder()) com a referencia (liga/referencia.py), campo a campo.

    make conferir e=3        (no terminal)
    conferir(3)              (no notebook)

Numeros exatos: inteiro tem que bater na mosca; valor em reais, com tolerancia
de 1 centavo. Algumas etapas tambem precisam deixar um arquivo (um grafico, um
modulo, um teste): a conferencia avisa se faltar.
"""
import os
import sys

from liga import referencia
from liga.dados import A, C, F, N, R, RAIZ, V, resposta

TOLERANCIA = 0.02

TITULO = {
    1: "Python para analisar", 2: "Computacao numerica com NumPy",
    3: "Manipulacao de dados com pandas", 4: "Limpar e remodelar",
    5: "Visualizar", 6: "Atributos e pre-processamento",
    7: "Reproduzir", 8: "O codigo da IA",
}
PASTA = {
    1: "trilha/01_python_para_analisar", 2: "trilha/02_numpy",
    3: "trilha/03_pandas", 4: "trilha/04_limpar_e_remodelar",
    5: "trilha/05_visualizar", 6: "trilha/06_atributos",
    7: "trilha/07_reproduzir", 8: "trilha/08_codigo_da_ia",
}
# o nome legivel de cada campo
CAMPO = {
    "n_pedidos": "numero de pedidos", "valor_total_aprovado": "valor total dos aprovados",
    "media_aprovado": "valor medio dos aprovados", "desvio_aprovado": "desvio padrao dos aprovados",
    "faturamento_sp": "faturamento de SP", "clientes_mg": "clientes de MG",
    "n_sem_duplicatas": "pedidos sem duplicatas", "faturamento_eletronicos": "faturamento de Eletronicos",
    "mes_maior_faturamento": "mes de maior faturamento", "faturamento_do_mes": "faturamento desse mes",
    "id_pedido": "pedido", "qtd_pedidos_anteriores": "pedidos anteriores do cliente",
    "receita_julho": "receita de julho", "ticket_medio_honesto": "ticket medio honesto",
}
DICAS = {
    (1, "n_pedidos"): "conte todos os pedidos do arquivo, de qualquer status: confira se ficou algum filtro",
    (1, "valor_total_aprovado"): "some so os pedidos com status 'aprovado'",
    (2, "media_aprovado"): "a media e so dos pedidos com status 'aprovado': confira o filtro antes da conta",
    (2, "desvio_aprovado"): "desvio padrao populacional: np.std(..., ddof=0)",
    (3, "clientes_mg"): "conte CLIENTES de MG, nao pedidos",
    (3, "faturamento_sp"): "junte pedidos aprovados com clientes e some o valor por UF",
    (4, "n_sem_duplicatas"): "tire as linhas repetidas por id_pedido antes de contar",
    (4, "faturamento_eletronicos"): "padronize a categoria (tire espacos e a caixa) antes de filtrar",
    (5, "mes_maior_faturamento"): "grave o mes como texto no formato «AAAA-MM» (ano-mes)",
    (5, "faturamento_do_mes"): "agrupe por mes o valor dos aprovados e pegue o maior",
    (6, "qtd_pedidos_anteriores"): "conte so os pedidos do mesmo cliente com data ANTERIOR a este",
    (7, "receita_julho"): "a funcao receita_por_mes deve somar so os aprovados",
    (8, "ticket_medio_honesto"): "o ticket medio e dos pedidos APROVADOS (sem cancelados nem devolvidos)",
}


def _fmt(v):
    if isinstance(v, float):
        return ("{:,.2f}".format(v)).replace(",", "X").replace(".", ",").replace("X", ".")
    if isinstance(v, int):
        return "{:,}".format(v).replace(",", ".")
    return str(v)


def _bate(esp, got):
    if isinstance(esp, bool):
        return esp == got
    if isinstance(esp, (int, float)) and isinstance(got, (int, float)):
        if isinstance(esp, float) or isinstance(got, float):
            return abs(float(esp) - float(got)) <= TOLERANCIA
        return esp == got
    return esp == got


def _certo_mas_texto(esp, got):
    """O numero certo, gravado entre aspas ("1234.56", "1.234,56" ou "R$ 1.234,56")."""
    if not isinstance(esp, (int, float)) or not isinstance(got, str):
        return False
    s = got.replace("R$", "").strip()
    for t in (s, s.replace(".", "").replace(",", ".")):
        try:
            if _bate(esp, float(t)):
                return True
        except ValueError:
            pass
    return False


# a etapa 8: um devolvido e um cancelado caros, que nao podem entrar na conta
AMOSTRA_IA = [(1, 40.0, "aprovado"), (2, 60.0, "aprovado"), (3, 900.0, "devolvido"),
              (4, 500.0, "cancelado")]


def _ticket_do_aluno():
    """Roda a ticket_medio de analise/sugestao_ia.py na amostra: (certo, o que houve)."""
    import pandas as pd
    caminho = os.path.join(RAIZ, "analise", "sugestao_ia.py")
    modulo = {"__name__": "sugestao_ia"}
    try:
        with open(caminho, encoding="utf-8") as f:
            exec(compile(f.read(), caminho, "exec"), modulo)
        amostra = pd.DataFrame(AMOSTRA_IA, columns=["id_pedido", "valor", "status"])
        obtido = float(modulo["ticket_medio"](amostra))
    except Exception as e:                            # noqa: BLE001
        return False, "a função deu erro: %s: %s" % (type(e).__name__, e)
    if _bate(50.0, obtido):
        return True, ""
    return False, ("numa amostra com um pedido devolvido e um cancelado, ela ainda conta "
                   "pedido que não é aprovado")


def examinar(etapa):
    """Confere UMA etapa e devolve (linhas do relatorio, pendencias)."""
    linhas, pend = [], []

    def ok(t):
        linhas.append("  %s✅%s %s" % (V, F, t))

    def erro(t, *det):
        pend.append(t)
        linhas.append("  %s❌%s %s" % (R, F, t))
        for d in det:
            linhas.append("       %s" % d)

    esp = referencia.esperado(etapa)
    got = resposta(etapa)
    if not isinstance(got, dict):
        erro("a etapa %d ainda nao foi respondida" % etapa,
             "falta preencher a célula «Sua vez» de notebooks/%s.ipynb: troque cada None pela sua conta"
             % PASTA[etapa].split("/")[1],
             "e rode a célula, que grava com responder(%d, ...)" % etapa)
        return linhas, pend

    for chave, valor_esp in esp.items():
        rotulo = CAMPO.get(chave, chave)
        if chave not in got:
            erro("falta o campo '%s' (%s) na sua resposta" % (chave, rotulo))
            continue
        if _bate(valor_esp, got[chave]):
            ok("%s: %s" % (rotulo, _fmt(valor_esp)))
        else:
            det = ["a sua resposta: %s" % _fmt(got[chave])]
            if _certo_mas_texto(valor_esp, got[chave]):
                det.append("o numero foi gravado como texto")
            if (etapa, chave) in DICAS:
                det.append("dica: " + DICAS[(etapa, chave)])
            erro("%s: diferente do esperado" % rotulo, *det)

    for arq in referencia.ARQUIVOS.get(etapa, []):
        if os.path.isfile(os.path.join(RAIZ, arq)):
            ok("o arquivo %s existe" % arq)
        else:
            erro("falta o arquivo %s" % arq,
                 "esta etapa pede que voce o crie (veja o roteiro: %s/README.md)" % PASTA[etapa])

    if etapa == 8 and os.path.isfile(os.path.join(RAIZ, "analise", "sugestao_ia.py")):
        certo, houve = _ticket_do_aluno()
        if certo:
            ok("a sua ticket_medio conta só os aprovados")
        else:
            erro("a ticket_medio de analise/sugestao_ia.py ainda não está certa", houve,
                 "corrija o filtro na célula «Sua vez» de notebooks/08_codigo_da_ia.ipynb e rode a célula")
    return linhas, pend


def conferiu(etapa, silencioso=True):
    linhas, pend = examinar(etapa)
    if not silencioso:
        print()
        print("%sConferindo a etapa %d - %s%s" % (N, etapa, TITULO[etapa], F))
        print()
        print("\n".join(linhas))
        print()
        if pend:
            print("%s❌ %d pendencia(s) na etapa %d.%s Corrija e confira de novo."
                  % (R, len(pend), etapa, F))
            print("   %s🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo "
                  "resolve. Leia o «FAQ» do curso, rode make conferir e=%d para ver o que falta e peça "
                  "ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado "
                  "ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde "
                  "com uma dica enigmática, nunca com a resposta pronta.%s" % (C, etapa, F))
        else:
            print("%s✅ Etapa %d conferida!%s" % (V, etapa, F))
        print()
    return not pend


def conferir(etapa):
    """Confere uma etapa e mostra o relatorio (uso no notebook)."""
    conferiu(etapa, silencioso=False)


def main():
    etapa = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 0
    if etapa not in referencia.TABELA:
        print("uso: python -m liga.conferir N   (N de 1 a 8)")
        return 2
    return 0 if conferiu(etapa, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
