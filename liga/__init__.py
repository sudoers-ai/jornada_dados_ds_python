# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina. Nos notebooks:

    from liga import pedidos, clientes, pedidos_bruto, responder, conferir, progresso

    pedidos()                    -> os 5000 pedidos limpos (DataFrame)
    clientes()                   -> os 500 clientes
    pedidos_bruto()              -> os pedidos sujos (etapa 4)
    responder(3, {...})          -> grava a SUA resposta de uma etapa
    conferir(3)                  -> confere a etapa 3
    progresso()                  -> o seu placar
"""
from liga.dados import clientes, pedidos, pedidos_bruto, responder   # noqa: F401
from liga.conferir import conferir                                   # noqa: F401
from liga.progresso import progresso                                 # noqa: F401
