# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, do jeito que o aluno faria, e confere
que todas as etapas fecham. Ferramenta de quem MANTEM o repositorio:

    make testar-trilha                        (apaga o trabalho do aluno e roda tudo)
    make testar-trilha args="--notebook 03"   (roda SO o notebook 03)

Os notebooks originais NAO sao alterados (o aluno os recebe sem saida).
Falha se qualquer celula der erro, se uma etapa nao conferir ou se o teste
do aluno (analise/) nao passar.
"""
import glob
import os
import shutil
import subprocess
import sys
import time

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.dados import R, V, F, C                    # noqa: E402
from liga.conferir import conferiu                   # noqa: E402


def rodar(caminho, salvar):
    nome = os.path.basename(caminho)
    inicio = time.time()
    nb = nbformat.read(caminho, as_version=4)
    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    try:
        ep.preprocess(nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})
    except Exception as e:                            # noqa: BLE001
        print("%s❌ %s quebrou:%s\n%s" % (R, nome, F, str(e)[-1500:]))
        return False
    print("  %s✅%s %-32s %s(%.0fs)%s" % (V, F, nome, C, time.time() - inicio, F))
    if salvar:
        os.makedirs(os.path.join(RAIZ, "saida"), exist_ok=True)
        nbformat.write(nb, os.path.join(RAIZ, "saida", nome))
    return True


def limpar_trabalho():
    for nome in ("respostas", "analise", "chamados", "cenarios_dados"):
        shutil.rmtree(os.path.join(RAIZ, nome), ignore_errors=True)
    p = os.path.join(RAIZ, ".cenarios.json")
    if os.path.isfile(p):
        os.remove(p)


def main():
    salvar = "--salvar" in sys.argv
    if "--notebook" in sys.argv:
        prefixo = sys.argv[sys.argv.index("--notebook") + 1:][:1]
        achados = sorted(glob.glob(os.path.join(RAIZ, "notebooks", "%s*.ipynb" % (prefixo[0] if prefixo else "?"))))
        if len(achados) != 1:
            print("uso: make testar-trilha args=\"--notebook 03\"   (o numero, de 01 a 08)")
            return 2
        return 0 if rodar(achados[0], salvar) else 1

    print("Limpando o trabalho do aluno (respostas, analise, chamados)...")
    limpar_trabalho()
    for caminho in sorted(glob.glob(os.path.join(RAIZ, "notebooks", "*.ipynb"))):
        if not rodar(caminho, salvar):
            return 1
    print()
    ok = all(conferiu(n) for n in range(1, 9))
    # o teste do aluno (etapa 8) tem que passar
    teste = subprocess.run(["python", "-m", "pytest", "-q", os.path.join(RAIZ, "analise")],
                           cwd=RAIZ, capture_output=True, text=True)
    pytest_ok = teste.returncode == 0
    if not pytest_ok:
        print("%s❌ pytest em analise/ falhou:%s\n%s" % (R, F, teste.stdout[-800:]))
    print(("%s✅ Trilha executada, 8 etapas conferidas e o teste do aluno passou.%s" if ok and pytest_ok
           else "%s❌ Alguma etapa nao fechou.%s") % (V if ok and pytest_ok else R, F))
    return 0 if ok and pytest_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
