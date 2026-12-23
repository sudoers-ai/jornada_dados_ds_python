# 8️⃣ O código da IA

> ⬅️ Anterior: [7. Reproduzir](../07_reproduzir/README.md) · [README principal](../../README.md) · Etapa 8 de 8

| | |
|---|---|
| **Notebook** | `notebooks/08_codigo_da_ia.ipynb` |
| **Você pratica** | revisar e testar o código sugerido por uma IA |
| **A prova** | `make conferir e=8` |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

Um assistente de IA sugeriu uma função para o **ticket médio**. Ela **roda**, mas o número
sai errado: o filtro `status != "cancelado"` deixa os **devolvidos** entrarem na conta. O
jeito de pegar isso não é "olhar e achar bonito" — é **escrever um teste** que expõe o
defeito. Esta etapa é sobre desconfiar do código que roda.

## ▶️ Passo a passo

1. Abra **`08_codigo_da_ia.ipynb`**.
2. Leia o trecho sugerido pela IA e o defeito. O notebook cria `analise/sugestao_ia.py`
   (ainda com o defeito) e `analise/teste_sugestao_ia.py` (um teste com um devolvido caro
   que pega o defeito) e roda o pytest. Na primeira vez o teste **falha**.
3. Faça a seção **🙋 Sua vez** e rode `conferir(8)`.

## 🙋 Sua vez

Corrija o filtro dentro de `ticket_medio`, na célula que grava o módulo, e rode o teste
até passar. Depois, com a função **corrigida**, grave o **ticket médio honesto** (pedidos
aprovados, 2 casas) sobre os dados da Liga, trocando o `None` da última célula «Sua vez».

## ✔️ A prova

<!-- rodar: shell -->
```bash
make conferir e=8
```

```text
Conferindo a etapa 8 - O codigo da IA (trilha/08_codigo_da_ia/README.md)

  ✅ ticket medio honesto: ...
  ✅ o arquivo analise/sugestao_ia.py existe
  ✅ o arquivo analise/teste_sugestao_ia.py existe

✅ Etapa 8 conferida. Roteiro seguinte: desafios/desafios.md
```

> **Qual regra?** O ticket médio é a média de valor dos pedidos **aprovados**.
> A média sobre **todos** os pedidos da loja — o ticket médio bruto — é R$ 19.038,56.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=8` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Texto para SQL usando Inteligência Artificial (LLM)](https://www.youtube.com/watch?v=fPJu9pHw4P8)
- [O que dá pra fazer com OpenClaw no dia a dia? Um uso real](https://www.youtube.com/watch?v=xuJ1Izuq81Y)
<!-- videos:fim -->

## ✅ Antes de seguir

* [ ] Sei escrever um teste que pega um defeito de lógica
* [ ] Entendo que "o código roda" não quer dizer "o número está certo"
* [ ] `make conferir e=8` termina com **✅ Etapa 8 conferida**

---

# 🏁 Trilha completa! Siga para os [desafios](../../desafios/desafios.md)
