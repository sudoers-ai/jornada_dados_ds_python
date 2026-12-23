# 1️⃣ Python para analisar

> ⬅️ [README principal](../../README.md) · Próxima: [2. NumPy](../02_numpy/README.md) · Etapa 1 de 8

| | |
|---|---|
| **Notebook** | `notebooks/01_python_para_analisar.ipynb` |
| **Você pratica** | ler um arquivo, listas, dicionários, funções e laços |
| **A prova** | `make conferir e=1` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Antes de qualquer biblioteca, você precisa conseguir responder uma pergunta simples
com Python puro: abrir um arquivo, percorrer os dados e somar. É a base de tudo que vem
depois — e é o que garante que você entende o que o pandas faz "por baixo".

## ▶️ Passo a passo

1. Abra **`01_python_para_analisar.ipynb`** no JupyterLab.
2. Rode as células na ordem, lendo o texto. Você lê `dados/pedidos.csv` com o módulo
   `csv`, filtra os aprovados com uma função e soma com um laço o valor dos devolvidos.
3. Faça a seção **🙋 Sua vez** e rode a célula `conferir(1)`.

## 🙋 Sua vez

Responda, **só com Python** (sem pandas): quantos pedidos existem no arquivo e qual é o
**valor total dos aprovados** (arredondado a 2 casas). No notebook, troque cada `None` da
célula «Sua vez» pela sua conta e rode a célula, que grava com `responder(1, {...})`.

## ✔️ A prova

No terminal, na pasta do repositório:

<!-- rodar: shell -->
```bash
make conferir e=1
```

```text
Conferindo a etapa 1 - Python para analisar (trilha/01_python_para_analisar/README.md)

  ✅ numero de pedidos: ...
  ✅ valor total dos aprovados: ...

✅ Etapa 1 conferida. Roteiro seguinte: trilha/02_numpy/README.md
```

> **Qual regra?** Faturamento aqui é só o que **entrou de fato**: os pedidos com status
> `aprovado`. O status, nesta disciplina, é `aprovado`, `cancelado` ou `devolvido`. A loja
> vendeu, no **bruto** (todos os pedidos), R$ 95.192.779,05.

Saiu um ❌? O texto diz o que está diferente e dá uma dica. Corrija no notebook, rode a
célula de novo e confira outra vez.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Python  Programar Virou Quase uma Conversa](https://www.youtube.com/shorts/fLYaOSMTjXg) — corte rápido
- [Python (1.12) - Tipos de dados](https://www.youtube.com/watch?v=AXJEvDkK6EY)
- [Python (1,14) - Listas, tuplas, sets e dicionários](https://www.youtube.com/watch?v=O2inXBvcvrQ)
- [Python (1.15) - Funções](https://www.youtube.com/watch?v=n_qDriajd1M)
- [Python (1.21) - Instruções e condicionais](https://www.youtube.com/watch?v=1tKtRBDBU04)
- [Python (1.22) - Laços e repetições](https://www.youtube.com/watch?v=ef5vDFjsFkI)
- [Python (1.13) - Operadores](https://www.youtube.com/watch?v=LVdG3_aZvIk)
- [Python (1.16) - Funções parte 2](https://www.youtube.com/watch?v=o_pZgKb33O4)
- [Python (1.17) Funções - parte 3](https://www.youtube.com/watch?v=ep43Y_KtHiY)
<!-- videos:fim -->

## ✅ Antes de seguir

* [ ] Sei abrir um CSV e percorrer as linhas com um laço
* [ ] Sei escrever uma função que filtra uma lista
* [ ] `make conferir e=1` termina com **✅ Etapa 1 conferida**

---

# ➡️ Continue em [trilha/02_numpy/README.md](../02_numpy/README.md)
