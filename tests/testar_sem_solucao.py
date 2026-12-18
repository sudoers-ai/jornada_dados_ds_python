# -*- coding: utf-8 -*-
"""
Prova publica (roda nos servidores gratuitos do GitHub): confere que, SEM
nenhuma resposta gravada, todas as 8 etapas da trilha REPROVAM. E a garantia
de que o repositorio publico nao traz gabarito vazado.

    make testar-sem-solucao   (etapas reprovam + chamados reprovam + testar-docs)

So LE: guarda a pasta respostas/ do aluno (se houver) e devolve no fim.
Nao imprime nenhum numero nem resposta: so o nome da etapa e reprovado/ok.
"""
import os
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.conferir import conferiu, TITULO          # noqa: E402
from liga.dados import R, V, F                       # noqa: E402

GUARDAR = ("respostas", "analise")


def main():
    guarda = tempfile.mkdtemp()
    movidas = []
    for nome in GUARDAR:
        p = os.path.join(RAIZ, nome)
        if os.path.isdir(p):
            shutil.move(p, os.path.join(guarda, nome))
            movidas.append(nome)

    vazaram = []
    try:
        for n in range(1, 9):
            if conferiu(n):
                vazaram.append(n)
                print("  %s❌%s etapa %d (%s) passou SEM resposta" % (R, F, n, TITULO[n]))
            else:
                print("  %s✅%s etapa %d reprova sem resposta" % (V, F, n))
    finally:
        for nome in movidas:
            dst = os.path.join(RAIZ, nome)
            if os.path.isdir(dst):
                shutil.rmtree(dst)
            shutil.move(os.path.join(guarda, nome), dst)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if vazaram:
        print("%s❌ %d etapa(s) passaram sem resposta (gabarito vazado?).%s" % (R, len(vazaram), F))
        return 1
    print("%s✅ as 8 etapas reprovam sem resposta.%s" % (V, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
