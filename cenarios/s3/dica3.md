**Como resolver**

Aplique as guardas, conte o que saiu e meça a inflação:

```python
limpo = ped.drop_duplicates("id_pedido")
limpo = limpo[(limpo["status"] == "aprovado") & (limpo["valor"] > 0)]
faturamento_limpo = round(float(limpo["valor"].sum()), 2)
n_rejeitados = int(len(ped) - len(limpo))
inflacao = round(float(ped["valor"].sum()) - faturamento_limpo, 2)
```

Rode de novo (`make rodar f=chamados/s3.py`) e confira
(`make conferir c=s3`).
