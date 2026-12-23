# -*- coding: utf-8 -*-
"""
Prova publica (roda nos servidores gratuitos do GitHub): roda os notebooks como
o aluno os recebe, sem preencher nada, e confere que todas as 8 etapas da trilha
REPROVAM. E a garantia de que «executar tudo» nao aprova e de que o repositorio
publico nao traz resposta pronta.

    make testar-sem-solucao   (etapas reprovam + chamados reprovam + testar-docs)

Guarda as pastas respostas/ e analise/ do aluno (se houver) e devolve no fim.
Nao imprime nenhum numero nem resposta: so o nome da etapa e reprovado/ok.
"""
import glob
import os
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import referencia                          # noqa: E402
from liga.conferir import conferiu, TITULO          # noqa: E402
from liga.dados import R, V, F, responder            # noqa: E402
from testar_trilha import rodar                      # noqa: E402

GUARDAR = ("respostas", "analise")


def main():
    guarda = tempfile.mkdtemp()
    movidas = []
    for nome in GUARDAR:
        p = os.path.join(RAIZ, nome)
        if os.path.isdir(p):
            shutil.move(p, os.path.join(guarda, nome))
            movidas.append(nome)

    vazaram, quebrados = [], []
    try:
        for caminho in sorted(glob.glob(os.path.join(RAIZ, "notebooks", "*.ipynb"))):
            if not rodar(caminho, False):
                quebrados.append(os.path.basename(caminho))
        for n in range(1, 9):
            if conferiu(n):
                vazaram.append(n)
                print("  %s❌%s etapa %d (%s) passou SEM resposta" % (R, F, n, TITULO[n]))
            else:
                print("  %s✅%s etapa %d reprova sem resposta" % (V, F, n))
        # etapa 8: o numero certo nao basta, o codigo da IA tem de estar corrigido
        responder(8, referencia.esperado(8))
        if conferiu(8):
            vazaram.append(8)
            print("  %s❌%s etapa 8 aprova com o código da IA ainda errado" % (R, F))
        else:
            print("  %s✅%s etapa 8 reprova com o código da IA ainda errado" % (V, F))
    finally:
        for nome in GUARDAR:
            dst = os.path.join(RAIZ, nome)
            if os.path.isdir(dst):
                shutil.rmtree(dst)
            if nome in movidas:
                shutil.move(os.path.join(guarda, nome), dst)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if vazaram:
        print("%s❌ %d etapa(s) passaram sem resposta.%s" % (R, len(vazaram), F))
        return 1
    if quebrados:
        print("%s❌ notebook(s) com erro sem preencher: %s%s" % (R, ", ".join(quebrados), F))
        return 1
    print("%s✅ as 8 etapas reprovam sem resposta.%s" % (V, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
