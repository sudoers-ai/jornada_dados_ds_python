**O que está errado**

A série foi montada só com os dias que **tiveram** venda (o \`groupby\` por dia só
cria linha onde havia pedido). Os dias de venda zero não existem na tabela, então
somem do gráfico.
