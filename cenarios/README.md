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

## Os três do Pleno

| | O chamado | Está resolvido quando |
|---|---|---|
| 🟡 p1 | "O notebook leva uma hora" | a soma das posições bate e a conta roda em poucos segundos (sem o laço dentro do laço) |
| 🟡 p2 | "O total por departamento não fecha" | a soma dos departamentos volta a bater com o faturamento total (uma categoria estava repetida no de-para) |
| 🟡 p3 | "O ticket médio da diretoria não bate com o meu" | o ticket médio geral está certo e o aluno reproduz a média das médias por categoria |

## Os três do Sênior

| | O chamado | Está resolvido quando |
|---|---|---|
| 🔴 s1 | "O código da IA roda, mas o número está errado" | o aluno mostra a taxa de aprovação certa, a que o código da IA devolve e a diferença em pontos percentuais |
| 🔴 s2 | "O atributo usou o que ainda não tinha acontecido" | a média anterior (point-in-time) bate e o aluno diz quantos pedidos vazavam informação do futuro |
| 🔴 s3 | "A diretoria recebeu um número que um dado ruim inflou" | o faturamento limpo bate, o número de linhas barradas está certo e o aluno mostra o quanto o dado ruim inflava |

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.errada*.py (reprovam) e PASTA/<c>.py (passa)
```

O teste guarda e devolve o estado do aluno, e falha se os dados base mudarem.
