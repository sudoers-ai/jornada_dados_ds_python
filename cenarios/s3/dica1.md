**Onde olhar**

Confira as três sujeiras no arquivo:

```python
ped["id_pedido"].duplicated().sum()     # linhas repetidas
(ped["valor"] <= 0).sum()               # valor negativo ou zero
(ped["status"] != "aprovado").sum()     # linhas que nao estao aprovadas
```
