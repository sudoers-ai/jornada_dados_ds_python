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
| Mudei os dados sem querer | `rm -rf dados && make gerar` recria os dados (iguais em qualquer máquina). |
| Preciso de ajuda do instrutor | `make diagnostico` e mande a saída. |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
