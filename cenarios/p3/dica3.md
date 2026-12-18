**Como resolver**

Calcule os dois e grave cada um na sua chave:

```python
geral = round(float(apr["valor"].mean()), 2)
diretoria = round(float(apr.groupby("categoria")["valor"].mean().mean()), 2)
```

Rode de novo (`make rodar f=chamados/p3.py`) e confira
(`make conferir c=p3`).
