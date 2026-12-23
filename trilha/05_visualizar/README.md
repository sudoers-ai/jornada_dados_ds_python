# 5️⃣ Visualizar

> ⬅️ Anterior: [4. Limpar](../04_limpar_e_remodelar/README.md) · Próxima: [6. Atributos](../06_atributos/README.md) · Etapa 5 de 8

| | |
|---|---|
| **Notebook** | `notebooks/05_visualizar.ipynb` |
| **Você pratica** | Matplotlib, Seaborn e a agregação certa |
| **A prova** | `make conferir e=5` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Um gráfico engana quando usa a agregação errada. Aqui você faz dois gráficos honestos
(faturamento por mês e por categoria), salva em `respostas/` e grava o número que está
por trás de um deles.

## ▶️ Passo a passo

1. Abra **`05_visualizar.ipynb`**.
2. Rode as seções: barras do faturamento mensal (Matplotlib) e por categoria (Seaborn).
   Cada gráfico é salvo em `respostas/`.
3. Faça a seção **🙋 Sua vez** e rode `conferir(5)`.

## 🙋 Sua vez

Qual foi o **mês de maior faturamento** e **quanto** ele faturou (2 casas)? Grave os dois, com o mês no formato «AAAA-MM».
Os dois gráficos precisam estar salvos em `respostas/`. No notebook, troque cada `None` da
célula «Sua vez» pela sua conta e rode a célula.

## ✔️ A prova

<!-- rodar: shell -->
```bash
make conferir e=5
```

```text
Conferindo a etapa 5 - Visualizar (trilha/05_visualizar/README.md)

  ✅ mes de maior faturamento: ...
  ✅ faturamento desse mes: ...
  ✅ o arquivo respostas/faturamento_mensal.png existe
  ✅ o arquivo respostas/vendas_por_categoria.png existe

✅ Etapa 5 conferida. Roteiro seguinte: trilha/06_atributos/README.md
```

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [A VERDADE sobre Visualizações e Modelos de Dados!](https://www.youtube.com/shorts/ewjuzvpufPY) — corte rápido
- [Python (1.26) - Introdução, manipulação e visualização de dados no Pandas](https://www.youtube.com/watch?v=DMOymoucCLc)
- [Aula 09 - Fazendo EDA no Tintanic (Classificação)](https://www.youtube.com/watch?v=YSgRP76UBq8)
<!-- videos:fim -->

## ✅ Antes de seguir

* [ ] Sei fazer um gráfico de barras a partir de um `groupby`
* [ ] Sei salvar um gráfico num arquivo
* [ ] `make conferir e=5` termina com **✅ Etapa 5 conferida**

---

# ➡️ Continue em [trilha/06_atributos/README.md](../06_atributos/README.md)
