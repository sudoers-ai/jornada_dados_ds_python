**Onde olhar**

Compare o total de linhas do arquivo com o número de \`id_pedido\` diferentes:

\`\`\`python
len(ped), ped["id_pedido"].nunique()
\`\`\`

Se os dois não baterem, há linhas repetidas.
