# 6️⃣ Atributos e pré-processamento (sem vazamento)

> ⬅️ Anterior: [5. Visualizar](../05_visualizar/README.md) · Próxima: [7. Reproduzir](../07_reproduzir/README.md) · Etapa 6 de 8

| | |
|---|---|
| **Notebook** | `notebooks/06_atributos.ipynb` |
| **Você pratica** | criar um atributo que **não usa o futuro** |
| **A prova** | `make conferir e=6` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Criar um atributo é fácil; criar um que **não vaza informação do futuro** é o que separa
a análise séria da enganosa. O atributo de hoje: "quantos pedidos este cliente já tinha
feito **antes** deste pedido". Contar tudo (o jeito fácil) inclui o presente e o futuro —
e faz um modelo parecer ótimo no teste e falhar na vida real.

## ▶️ Passo a passo

1. Abra **`06_atributos.ipynb`**.
2. Rode as seções: o jeito errado (conta tudo) e o jeito certo (só o que tem data
   **anterior** ao pedido), lado a lado, para o pedido `1500`.
3. Faça a seção **🙋 Sua vez** e rode `conferir(6)`.

## 🙋 Sua vez

Grave, para o pedido `3667`, quantos pedidos o cliente já tinha feito **antes** deste
(sem contar este nem os futuros). É a mesma ideia do exemplo, agora com outro pedido: faça
a conta na célula «Sua vez», troque o `None` e rode a célula.

## ✔️ A prova

<!-- rodar: shell -->
```bash
make conferir e=6
```

```text
Conferindo a etapa 6 - Atributos e pre-processamento (trilha/06_atributos/README.md)

  ✅ pedido: 3.667
  ✅ pedidos anteriores do cliente: ...

✅ Etapa 6 conferida. Roteiro seguinte: trilha/07_reproduzir/README.md
```

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Feature Store está mudando o jogo no Machine Learning](https://www.youtube.com/shorts/jC7NVm31doc) — corte rápido
- [Aula 13 - Feature Engineering](https://www.youtube.com/watch?v=vG9AvjKCO5w)
- [Aula 12 - Imputação](https://www.youtube.com/watch?v=xj4fYhWtxAk)
- [Aula 14 - Escalonamento e Normalização](https://www.youtube.com/watch?v=pQHh4jxFTbs)
- [Aula 15 - Codificação](https://www.youtube.com/watch?v=HVCHbuFFGH8)
- [Aula 08 - O que é Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg)
<!-- videos:fim -->

## ✅ Antes de seguir

* [ ] Entendo o que é vazamento de dados (usar o futuro sem perceber)
* [ ] Sei criar um atributo que usa só o passado de cada linha
* [ ] `make conferir e=6` termina com **✅ Etapa 6 conferida**

---

# ➡️ Continue em [trilha/07_reproduzir/README.md](../07_reproduzir/README.md)
