# 3️⃣ Manipulação de dados com pandas

> ⬅️ Anterior: [2. NumPy](../02_numpy/README.md) · Próxima: [4. Limpar e remodelar](../04_limpar_e_remodelar/README.md) · Etapa 3 de 8

| | |
|---|---|
| **Notebook** | `notebooks/03_pandas.ipynb` |
| **Você pratica** | selecionar, filtrar, **juntar** (merge) e **agrupar** |
| **A prova** | `make conferir e=3` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

A maior parte da análise é este trio: escolher as linhas e colunas certas, **juntar**
tabelas pela chave e **agrupar** para resumir. A pergunta de negócio: quanto cada estado
faturou? A UF está em `clientes` e o valor em `pedidos` — é preciso juntar as duas.

## ▶️ Passo a passo

1. Abra **`03_pandas.ipynb`**.
2. Rode as seções: filtrar os aprovados, `merge` com os clientes pela chave
   `id_cliente` e `groupby` por UF contando os pedidos.
3. Faça a seção **🙋 Sua vez** e rode `conferir(3)`.

## 🙋 Sua vez

Grave o **faturamento de SP** (aprovados, 2 casas) e **quantos clientes são de MG**
(conte clientes, não pedidos). No notebook, troque cada `None` da célula «Sua vez» pela
sua conta e rode a célula.

## ✔️ A prova

<!-- rodar: shell -->
```bash
make conferir e=3
```

```text
Conferindo a etapa 3 - Manipulacao de dados com pandas (trilha/03_pandas/README.md)

  ✅ faturamento de SP: ...
  ✅ clientes de MG: ...

✅ Etapa 3 conferida. Roteiro seguinte: trilha/04_limpar_e_remodelar/README.md
```

> **Cuidado com o grão:** se o número de linhas explodir depois de um `merge`, a chave
> provavelmente repete em uma das tabelas. Conte antes de juntar.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Python (1.26) - Introdução, manipulação e visualização de dados no Pandas](https://www.youtube.com/watch?v=DMOymoucCLc)
- [Python (1.27) - Introdução, manipulação e visualização de Dados no Pandas - Parte 2](https://www.youtube.com/watch?v=K6NO40vcl_k)
- [Python (1.28) - Introdução, manipulação e visualização de Dados no Pandas - Parte 3](https://www.youtube.com/watch?v=2H38IZA3jd8)
- [Python (1.29) - Introdução, manipulação e visualização de Dados no Pandas - Parte 4](https://www.youtube.com/watch?v=9YFCfzlEEHc)
<!-- videos:fim -->

## ✅ Antes de seguir

* [ ] Sei filtrar linhas com uma condição
* [ ] Sei juntar duas tabelas com `merge` pela chave
* [ ] Sei agrupar e somar com `groupby`
* [ ] `make conferir e=3` termina com **✅ Etapa 3 conferida**

---

# ➡️ Continue em [trilha/04_limpar_e_remodelar/README.md](../04_limpar_e_remodelar/README.md)
