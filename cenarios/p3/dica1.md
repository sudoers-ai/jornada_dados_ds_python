**Onde olhar**

São duas contas diferentes. A sua: `apr["valor"].mean()` (média sobre os
pedidos). A da diretoria: `apr.groupby("categoria")["valor"].mean().mean()`
(média de cada categoria e depois a média dessas médias).
