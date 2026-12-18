**Como resolver**

Filtre antes de somar: fique só com \`status == "aprovado"\`.

\`\`\`python
aprovados = rel[rel["status"] == "aprovado"]
faturamento = round(float(aprovados["valor"].sum()), 2)
\`\`\`

Rode de novo (\`make rodar f=chamados/j1.py\`) e confira (\`make conferir c=j1\`).
