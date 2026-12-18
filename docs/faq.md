# ❓ FAQ

> ⬅️ [README principal](../README.md)

| Erro / situação | O que fazer |
|---|---|
| `make: command not found` | No Windows você está no PowerShell — abra o terminal do **Ubuntu**. No Linux/Mac, instale o `make` (veja o README). |
| `porta 9400 está ocupada` | Abra o `.env` e troque `PORTA_JUPYTER` por outra (ex.: 9401). Depois `make subir`. |
| O JupyterLab não abre no navegador | Confira o endereço com `make jupyter`. Rode `make status`: o serviço tem que estar verde. |
| `nao achei dados/pedidos.csv` | Rode `make subir` (ou `make gerar`): ele cria os dados. |
| Uma etapa não confere e não sei por quê | `make conferir e=N` diz o campo errado, o seu valor e o esperado, com uma dica. |
| Quero recomeçar uma etapa | `make refazer e=N` apaga a sua resposta daquela etapa. |
| Travei de vez numa etapa | `make gabarito e=N` grava a resposta pronta (e cria os arquivos que a etapa pede). |
| Mudei os dados sem querer | `rm -rf dados && make gerar` recria os dados (iguais em qualquer máquina). |
| Preciso de ajuda do instrutor | `make diagnostico` e mande a saída. |
