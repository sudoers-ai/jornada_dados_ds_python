**Como resolver**

Calcule a taxa certa, reproduza a da IA e tire a diferença em pontos percentuais:

```python
aprovados = (ped["status"] == "aprovado").sum()
taxa = round(aprovados / len(ped), 4)
taxa_ia = round(aprovados / (ped["status"] != "devolvido").sum(), 4)
dif = round((taxa_ia - taxa) * 100, 2)
```

Rode de novo (`make rodar f=chamados/s1.py`) e confira
(`make conferir c=s1`).
