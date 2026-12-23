# 7️⃣ Reproduzir

> ⬅️ Anterior: [6. Atributos](../06_atributos/README.md) · Próxima: [8. O código da IA](../08_codigo_da_ia/README.md) · Etapa 7 de 8

| | |
|---|---|
| **Notebook** | `notebooks/07_reproduzir.ipynb` |
| **Você pratica** | funções reutilizáveis, versões fixas e pytest |
| **A prova** | `make conferir e=7` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

É a história desta disciplina: o relatório de julho não podia ser refeito porque o
notebook só rodava "na ordem que o autor lembrava". A cura é tirar a lógica do notebook e
pôr numa **função** num módulo, com **versões fixas** e um **teste** que prova que ela faz
o que diz. Duas execuções limpas dão o mesmo resultado.

## ▶️ Passo a passo

1. Abra **`07_reproduzir.ipynb`**.
2. Rode as seções: o notebook cria `analise/analise.py` com a função `receita_por_mes` e
   a usa. As versões das bibliotecas vêm da imagem da família (fixada em `liga.versao`).
3. Faça a seção **🙋 Sua vez** e rode `conferir(7)`.

## 🙋 Sua vez

Usando a sua função `receita_por_mes`, grave a **receita de julho** (`2026-07`). O arquivo
`analise/analise.py` precisa existir. No notebook, troque o `None` da célula «Sua vez» e
rode a célula.

## ✔️ A prova

<!-- rodar: shell -->
```bash
make conferir e=7
```

```text
Conferindo a etapa 7 - Reproduzir (trilha/07_reproduzir/README.md)

  ✅ receita de julho: ...
  ✅ o arquivo analise/analise.py existe

✅ Etapa 7 conferida. Roteiro seguinte: trilha/08_codigo_da_ia/README.md
```

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=7` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs) — corte rápido
- [Aula 08 - Fluxo de Trabalho em Ciência de Dados](https://www.youtube.com/watch?v=lMcTlxLwEkA)
- [Aula 07 - Metodologia CRISP-DM](https://www.youtube.com/watch?v=lYmb30gK3DU)
<!-- videos:fim -->

## ✅ Antes de seguir

* [ ] Sei tirar uma lógica do notebook e pôr numa função num módulo
* [ ] Entendo por que fixar versões e semente ajuda a reproduzir
* [ ] `make conferir e=7` termina com **✅ Etapa 7 conferida**

---

# ➡️ Continue em [trilha/08_codigo_da_ia/README.md](../08_codigo_da_ia/README.md)
