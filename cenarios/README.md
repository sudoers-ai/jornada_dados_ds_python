# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu` e o que é "resolvido" |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o arquivo do aluno. O `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`. O `conferir` devolve `[(ok, texto)]`; `Recusa("...")` quando falta um pré-requisito |

O motor fica em `liga/cenarios.py`; o estado do aluno, em `.cenarios.json` e nas pastas
`chamados/`, `respostas/` e `cenarios_dados/`, todas fora do git.

## As regras

* **Nenhum atalho resolve.** O defeito fica num arquivo novo (em `cenarios_dados/`), que
  nem o `make gabarito` nem o `make subir` consertam.
* **Só vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
* **Os dados base não mudam.** A conferência recusa se `dados/` for alterado (há um
  `manifesto.json` com os hashes): o chamado se resolve no seu código, não nos dados.
* **A última linha diz o que falta,** em português: é ela que a Jornada mostra.
* **O repositório não sabe de moedas.** O relógio, o preço das dicas e as moedas são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior

| | O chamado | Está resolvido quando |
|---|---|---|
| 🟢 j1 | "O relatório de julho não fecha" | o faturamento de julho conta só os aprovados |
| 🟢 j2 | "A lista de clientes VIP veio com gente repetida" | cada cliente é contado uma vez (sem as linhas duplicadas) |
| 🟢 j3 | "O gráfico de vendas por dia tem buracos" | a série tem os 31 dias de julho (os sem venda com 0) e o total não muda |

Pleno (`p1`–`p3`) e Sênior (`s1`–`s3`) entram numa etapa seguinte.

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.errada*.py (reprovam) e PASTA/<c>.py (passa)
```

O teste guarda e devolve o estado do aluno, e falha se os dados base mudarem.
