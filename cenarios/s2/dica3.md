**Como resolver**

Soma e contagem acumuladas, sem contar o próprio pedido:

```python
import numpy as np
cnt = apr.groupby("id_cliente").cumcount()            # quantos vieram antes
soma_ant = apr.groupby("id_cliente")["valor"].cumsum() - apr["valor"]
media_ant = soma_ant / cnt.replace(0, np.nan)         # NaN quando nao ha anterior
geral = apr.groupby("id_cliente")["valor"].transform("mean")
soma = round(float(media_ant[cnt > 0].sum()), 2)
vazaram = int(((cnt > 0) & ~np.isclose(media_ant, geral)).sum())
```

Rode de novo (`make rodar f=chamados/s2.py`) e confira
(`make conferir c=s2`).
