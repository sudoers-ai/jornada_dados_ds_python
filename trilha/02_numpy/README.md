# 2️⃣ Computação numérica com NumPy

> ⬅️ Anterior: [1. Python](../01_python_para_analisar/README.md) · Próxima: [3. pandas](../03_pandas/README.md) · Etapa 2 de 8

| | |
|---|---|
| **Notebook** | `notebooks/02_numpy.ipynb` |
| **Você pratica** | vetorização: a mesma conta, sem laço |
| **A prova** | `make conferir e=2` |
| **Tempo** | 20 minutos |

## 🎯 Por que esta etapa existe

Na etapa 1 você somou com um laço. O NumPy faz a conta sobre o **vetor inteiro de uma
vez** — mais curto de escrever e muito mais rápido de rodar. É a engrenagem que está por
dentro do pandas.

## ▶️ Passo a passo

1. Abra **`02_numpy.ipynb`**.
2. Rode as células: você transforma a coluna `valor` de todos os pedidos num *array* do
   NumPy e calcula soma, média e desvio padrão **sem nenhum laço**.
3. Faça a seção **🙋 Sua vez** e rode `conferir(2)`.

## 🙋 Sua vez

Grave o **valor médio** e o **desvio padrão populacional** (`np.std(..., ddof=0)`) dos
pedidos aprovados, arredondados a 2 casas. No notebook, troque cada `None` da célula
«Sua vez»: primeiro o vetor só dos aprovados, depois as duas contas.

## ✔️ A prova

<!-- rodar: shell -->
```bash
make conferir e=2
```

```text
Conferindo a etapa 2 - Computacao numerica com NumPy (trilha/02_numpy/README.md)

  ✅ valor medio dos aprovados: ...
  ✅ desvio padrao dos aprovados: ...

✅ Etapa 2 conferida. Roteiro seguinte: trilha/03_pandas/README.md
```

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Entendi o que é vetorização (fazer a conta no vetor todo de uma vez)
* [ ] Sei que `np.std` usa o desvio padrão populacional por padrão
* [ ] `make conferir e=2` termina com **✅ Etapa 2 conferida**

---

# ➡️ Continue em [trilha/03_pandas/README.md](../03_pandas/README.md)
