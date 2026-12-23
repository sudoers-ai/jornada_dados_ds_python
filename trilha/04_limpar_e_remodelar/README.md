# 4️⃣ Limpar e remodelar

> ⬅️ Anterior: [3. pandas](../03_pandas/README.md) · Próxima: [5. Visualizar](../05_visualizar/README.md) · Etapa 4 de 8

| | |
|---|---|
| **Notebook** | `notebooks/04_limpar_e_remodelar.ipynb` |
| **Você pratica** | duplicatas, textos, datas e `pivot_table` |
| **A prova** | `make conferir e=4` |
| **Tempo** | 45 minutos |

## 🎯 Por que esta etapa existe

Dados reais chegam sujos. O arquivo `dados/pedidos_bruto.csv` tem **linhas repetidas**, a
**categoria** com caixa e espaços trocados e a **data** em dois formatos. Antes de
qualquer conta, é preciso deixar a tabela confiável — senão todo número sai errado.

## ▶️ Passo a passo

1. Abra **`04_limpar_e_remodelar.ipynb`**.
2. Rode as seções: tirar duplicatas (`drop_duplicates`), padronizar o texto
   (`str.strip().str.title()`), ler as datas (`pd.to_datetime(..., format="mixed")`) e
   remodelar com `pivot_table`.
3. Faça a seção **🙋 Sua vez** e rode `conferir(4)`.

## 🙋 Sua vez

Depois de limpar, grave quantos pedidos existem **sem as duplicatas** e o **faturamento
de Eletrônicos** (aprovados, 2 casas). No notebook, troque cada `None` da célula «Sua vez»
pela sua conta e rode a célula.

## ✔️ A prova

<!-- rodar: shell -->
```bash
make conferir e=4
```

```text
Conferindo a etapa 4 - Limpar e remodelar (trilha/04_limpar_e_remodelar/README.md)

  ✅ pedidos sem duplicatas: ...
  ✅ faturamento de Eletronicos: ...

✅ Etapa 4 conferida. Roteiro seguinte: trilha/05_visualizar/README.md
```

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos e artigos desta etapa

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
- [Python (1.18) - Manipulação de Strings](https://www.youtube.com/watch?v=mtrfnjeBCoU)
- [Python (1.19) - Manipulação de Strings](https://www.youtube.com/watch?v=aEy_AahvQD0)
- [Python (1.28) - Introdução, manipulação e visualização de Dados no Pandas - Parte 3](https://www.youtube.com/watch?v=2H38IZA3jd8)
- [Python (1.29) - Introdução, manipulação e visualização de Dados no Pandas - Parte 4](https://www.youtube.com/watch?v=9YFCfzlEEHc)
- [Similaridade entre String](https://medium.com/@aquino.vale/similaridade-entre-string-70f8dc2975c6) — artigo
<!-- videos:fim -->

## ✅ Antes de seguir

* [ ] Sei tirar linhas repetidas por uma chave
* [ ] Sei padronizar texto (espaços e caixa)
* [ ] Sei ler datas em formatos diferentes
* [ ] `make conferir e=4` termina com **✅ Etapa 4 conferida**

---

# ➡️ Continue em [trilha/05_visualizar/README.md](../05_visualizar/README.md)
