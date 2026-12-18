**Como resolver**

Ordene os valores uma vez e use busca binária: para cada valor, quantos são
maiores sai de `searchsorted`, sem laço.

```python
import numpy as np
vals = ped["valor"].to_numpy()
ordenado = np.sort(vals)
maiores = len(vals) - np.searchsorted(ordenado, vals, side="right")
soma = int(maiores.sum())
```

Marque o tempo com `time.perf_counter()` em volta da conta e grave em
`segundos`. Rode de novo (`make rodar f=chamados/p1.py`) e confira
(`make conferir c=p1`).
