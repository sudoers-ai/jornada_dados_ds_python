**Como resolver**

Tire as linhas repetidas antes de contar (ou conte \`id_pedido\` distintos):

\`\`\`python
ped = ped.drop_duplicates("id_pedido")
por_cliente = ped.groupby("id_cliente")["id_pedido"].count()
\`\`\`

Rode de novo (\`make rodar f=chamados/j2.py\`) e confira (\`make conferir c=j2\`).
