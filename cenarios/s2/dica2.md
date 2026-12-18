**O que está errado**

Usar `transform("mean")` dá a média de **todos** os pedidos do cliente, igual
para todas as linhas dele — então cada pedido enxerga os pedidos futuros. Isso é
vazamento. O certo é, em cada linha, a média só dos pedidos que vieram **antes**
dela.
