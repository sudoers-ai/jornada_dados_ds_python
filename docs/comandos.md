# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo `make` e o que ele faz. Rode-os na pasta do repositório.

## Ambiente

| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, porta e memória antes de subir |
| `make subir` | sobe o JupyterLab e gera os dados na primeira vez |
| `make status` | onde eu parei? o serviço e o resumo de cada etapa |
| `make derruba` | para o container, mantendo os dados e o seu trabalho |
| `make consertar` | recria o container sem apagar os dados |
| `make limpar` | apaga os containers (notebooks e respostas ficam) |
| `make logs` | segue os logs do JupyterLab |
| `make diagnostico` | junta tudo que o instrutor precisa para te ajudar |

## Trilha

| Comando | O que faz |
|---|---|
| `make conferir e=N` | confere a etapa N (de 0 a 8), item por item |
| `make progresso` | o seu placar |
| `make gabarito e=N` | grava a resposta pronta de uma etapa |
| `make refazer e=N` | apaga a sua resposta de uma etapa para refazer |
| `make rodar f=arquivo.py` | roda um arquivo .py no container, como no notebook |

## Chamados do dia a dia

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados: abertos, resolvidos e as dicas vistas |
| `make cenario c=j1` | abre o chamado j1 |
| `make dica c=j1` | a próxima dica |
| `make conferir c=j1` | resolveu? sem estragar o resto? |
| `make cenario c=0` | desfaz os chamados abertos |

## Manutenção (quem mantém o repositório)

| Comando | O que faz |
|---|---|
| `make notebooks` | gera os notebooks a partir de `scripts/notebooks/*.txt` |
| `make testar-trilha` | executa todos os notebooks e confere |
| `make testar-cenarios` | abre, reprova e desfaz cada chamado |
| `make testar-docs` | confere links, comandos e notebooks da documentação |
