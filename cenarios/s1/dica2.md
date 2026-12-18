**O que está errado**

A função tira os devolvidos do denominador: `df[df["status"] != "devolvido"]`.
A taxa de aprovação é aprovados dividido pelo **total** de pedidos — todos os
status entram embaixo. Como a IA deixa os devolvidos de fora, o número vem inflado.
