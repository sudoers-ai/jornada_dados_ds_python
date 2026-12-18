**Como resolver**

Tire as linhas repetidas do de-para **antes** do merge:

```python
mapa = mapa.drop_duplicates("categoria")
dep = apr.merge(mapa, on="categoria", how="left")
fat = dep.groupby("departamento")["valor"].sum()
```

Rode de novo (`make rodar f=chamados/p2.py`) e confira
(`make conferir c=p2`).
