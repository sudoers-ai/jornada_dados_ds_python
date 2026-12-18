# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso  ou  progresso()"""
from liga.conferir import TITULO, conferiu
from liga.dados import C, F, N, V

ETAPAS = list(range(1, 9))


def progresso():
    feitas = 0
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    for n in ETAPAS:
        ok = conferiu(n)
        if ok:
            feitas += 1
            estado = "%s✅ conferida%s" % (V, F)
        else:
            estado = "%s⬜ a fazer%s" % (C, F)
        print("  Etapa %d  %-34s %s" % (n, TITULO[n], estado))
    total = len(ETAPAS)
    barra = "█" * feitas + "░" * (total - feitas)
    print()
    print("  %s  %d de %d etapas conferidas" % (barra, feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa. Siga para os desafios: desafios/desafios.md%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
