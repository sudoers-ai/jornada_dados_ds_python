# O atributo usou o que ainda não tinha acontecido

**De:** Diego, da Engenharia de Dados

Vamos subir amanhã um atributo novo: a **média de valor dos pedidos anteriores**
de cada cliente, para marcar quem costuma gastar mais. Do jeito que está, para
cada pedido ele usa a média de **todos** os pedidos daquele cliente — inclusive os
que vieram depois. Ou seja, o atributo olha o futuro.

Preciso do atributo certo, usando só os pedidos **anteriores** a cada um, e de
quantos pedidos tinham o valor contaminado pelo futuro. Subimos ou seguramos?

**Resolvido quando:** a soma da média anterior (point-in-time) bate com a de referência e você diz quantos pedidos vazavam informação do futuro.
