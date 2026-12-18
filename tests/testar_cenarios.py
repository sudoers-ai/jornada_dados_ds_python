# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), do jeito que o aluno faria.

    make testar-cenarios            abre, reprova, pede as dicas e desfaz cada chamado
    make testar-cenarios s=PASTA    e tambem roda PASTA/<c>.errada*.py (reprovam) e
                                    PASTA/<c>.py (passa)

As solucoes NAO ficam neste repositorio, que e publico. O estado do aluno
(.cenarios.json, chamados/, respostas/, cenarios_dados/) e guardado antes e
devolvido no fim. Falha se um chamado nao abre, se a conferencia passa sem ter
sido resolvido, se a solucao nao passa, se uma errada passa, se os dados base
mudam, ou se o desfazer deixa sobra.
"""
import contextlib
import glob
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios                            # noqa: E402
from liga.dados import R, V, F, C                    # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")
GUARDAR = (".cenarios.json", "chamados", "respostas", "cenarios_dados")


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    linhas = [l.strip() for l in ANSI.sub("", buf.getvalue()).splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def rodar_py(caminho):
    """Roda uma solucao .py no contexto do repositorio (como make rodar)."""
    subprocess.run(["python", caminho], cwd=RAIZ, check=False,
                   env=dict(os.environ, PYTHONPATH=RAIZ), capture_output=True, text=True)


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    guarda = tempfile.mkdtemp()
    for nome in GUARDAR:
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, nome))
        elif os.path.isfile(origem):
            shutil.copy2(origem, guarda)

    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  %s❌ %s: %s%s" % (R, c, texto, F))

    tem = []
    try:
        rodar("abrir", "0")
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "modelo.py", "cenario.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            if rodar("conferir", c)[0] == 0:
                falhou(c, "a conferencia passou com o chamado fechado")
            cod, ultima = rodar("abrir", c)
            if cod != 0:
                falhou(c, "nao abriu: " + ultima)
                continue
            cod, ultima = rodar("conferir", c)
            if cod == 0 or not ultima.startswith("❌"):
                falhou(c, "a conferencia passou sem resolver")
            else:
                print("  %s✅%s %s reprova o problema: %s%s%s" % (V, F, c, C, ultima, F))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                for errada in sorted(glob.glob(os.path.join(RAIZ, solucoes, c + ".errada*.py"))):
                    rodar_py(errada)
                    if rodar("conferir", c)[0] == 0:
                        falhou(c, "a errada %s passou (deveria reprovar)" % os.path.basename(errada))
                    else:
                        print("  %s✅%s %s reprova %s" % (V, F, c, os.path.basename(errada)))
                sol = os.path.join(RAIZ, solucoes, c + ".py")
                if not os.path.isfile(sol):
                    falhou(c, "sem solucao em %s" % sol)
                    continue
                rodar_py(sol)
                cod, ultima = rodar("conferir", c)
                if cod != 0:
                    falhou(c, "a solucao nao passou: " + ultima)
                else:
                    print("  %s✅%s %s aprova a solucao" % (V, F, c))
        rodar("abrir", "0")
        if not cenarios.dados_intactos():
            falhou("-", "os dados base (dados/) mudaram")
        sobra = glob.glob(os.path.join(RAIZ, "cenarios_dados", "*"))
        if sobra:
            falhou("c=0", "o desfazer deixou em cenarios_dados/: " + ", ".join(os.path.basename(s) for s in sobra))
    finally:
        rodar("abrir", "0")
        for nome in GUARDAR:
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome)
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%s✅ %d chamado(s) testados%s.%s" % (V, len(tem), " com as solucoes" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
