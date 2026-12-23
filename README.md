# 🐍 Liga Sudoers — Python para Ciência de Dados

> 🗺️ **Na Jornada, este curso é «O relatório que não dá para refazer».** Você faz a análise em Python que qualquer um roda de novo e chega no mesmo número.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ds_python) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**. Aqui você aprende a **analisar dados com Python** —
> pandas, NumPy, limpeza, visualização e reprodutibilidade — usando os pedidos da Liga
> Sudoers.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só precisa de
> Docker e `make`.

Bem-vindo. Você entra na Liga Sudoers como analista e herda um problema real: **o
relatório de julho não pode ser refeito**, porque o notebook que o gerava só rodava "na
ordem que o autor lembrava". Esta disciplina é sobre fazer análise em Python que **qualquer
pessoa consegue rodar de novo e chegar no mesmo número**.

---

## 🎯 O que você vai aprender

Não é "ciência de dados avançada": é o **Python do dia a dia de quem analisa dados**, do
jeito certo.

| Etapa | O que você pratica |
|---|---|
| **Python para analisar** | ler um arquivo, listas, dicionários, funções e laços |
| **NumPy** | a conta sem laço (vetorização) |
| **pandas** | selecionar, juntar (merge) e agrupar (groupby) |
| **Limpar e remodelar** | duplicatas, textos, datas e pivot |
| **Visualizar** | Matplotlib e Seaborn, com a agregação certa |
| **Atributos** | criar um atributo que **não usa o futuro** |
| **Reproduzir** | funções, versões fixas e testes com pytest |
| **O código da IA** | revisar e testar o código que uma IA sugere |

Ao final, cada etapa foi **conferida por números exatos**: como os dados saem iguais em
qualquer máquina, a resposta certa é a mesma para todo mundo.

---

## 🧭 Como a disciplina funciona

1. **Cada etapa é um notebook guiado.** Ele explica, mostra o erro comum e constrói o
   certo. Você roda célula por célula.
2. **Toda etapa termina com a sua resposta.** Na seção **🙋 Sua vez**, a célula vem com
   `None`: você faz a conta, troca o `None` e a célula grava com `responder(N, ...)`.
   Rodar o notebook sem preencher não aprova a etapa.
3. **A conferência compara a sua resposta com a referência.** `make conferir e=N` diz,
   campo a campo, o que bate e o que não bate, com uma dica.
4. **Dois comandos dizem onde você está.** `make status` mostra o resumo de cada etapa;
   `make conferir e=N` confere a etapa `N`.
5. 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`** — todos os comandos começam com ele
* [ ] ~2 GB de RAM livres e ~5 GB de disco (a imagem da Jornada já vem com tudo pronto)
* [ ] Um navegador (o JupyterLab abre nele)

> **Você não precisa instalar Python, Jupyter nem pandas.** Tudo roda dentro de um container.

### 🪟 Estou no Windows

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** (WSL2, Docker Desktop e
`make`). Depois, **todos os comandos da trilha são digitados no terminal do Ubuntu (WSL)**,
nunca no PowerShell. O JupyterLab você abre no navegador do próprio Windows.

### 🐧 Estou no Linux ou no Mac

Além do Docker, falta só o `make`: `sudo apt install make` (Ubuntu/Debian), `sudo dnf
install make` (Fedora) ou `xcode-select --install` (Mac).

---

## ▶️ Começando em 5 minutos

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_python.git
cd jornada_dados_ds_python
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_ds_python ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_ds_python` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

### 2. Confira se você tem o `make`

<!-- rodar: shell -->
```bash
make --version
```

### 3. Confira o terreno

<!-- rodar: shell -->
```bash
make verificar
```

### 4. Baixe as ferramentas e suba o ambiente

<!-- rodar: shell -->
```bash
make instalar
```

<!-- rodar: shell -->
```bash
make subir
```

`make instalar` baixa a imagem da Jornada (só na primeira vez; depois fica guardada no seu
computador). `make subir` liga o JupyterLab e **gera os dados** (um instante). No fim, abra
o JupyterLab em **http://localhost:9400**.

> Se um dia aparecer "há versão nova", é porque a Jornada melhorou as ferramentas. Enquanto
> você estiver no meio de um chamado, nada muda; quando quiser, feche os chamados abertos e
> rode `make atualizar`.

### 5. Veja onde você está

<!-- rodar: shell -->
```bash
make status
```

### 6. Confira o ambiente (etapa 0)

<!-- rodar: shell -->
```bash
make conferir e=0
```

```text
Conferindo a etapa 0 - Ambiente (README.md)

  ✅ o serviço jupyter está pronto (healthy)
  ✅ JupyterLab responde: http://localhost:9400
  ✅ os dados estão gerados: 500 clientes e 5000 pedidos em dados/
  ✅ os 8 notebooks da trilha estão na pasta notebooks/

✅ Etapa 0 conferida. Roteiro seguinte: trilha/01_python_para_analisar/README.md
```

---

## 🗺️ A trilha

Cada etapa tem um **roteiro** (README em `trilha/`) e um **notebook** (em `notebooks/`).
Leia o roteiro, depois abra o notebook. Siga na ordem.

| # | Etapa | Notebook | A prova |
|---|---|---|---|
| 1 | [Python para analisar](./trilha/01_python_para_analisar/README.md) | `01_python_para_analisar` | `make conferir e=1` |
| 2 | [NumPy](./trilha/02_numpy/README.md) | `02_numpy` | `make conferir e=2` |
| 3 | [pandas](./trilha/03_pandas/README.md) | `03_pandas` | `make conferir e=3` |
| 4 | [Limpar e remodelar](./trilha/04_limpar_e_remodelar/README.md) | `04_limpar_e_remodelar` | `make conferir e=4` |
| 5 | [Visualizar](./trilha/05_visualizar/README.md) | `05_visualizar` | `make conferir e=5` |
| 6 | [Atributos](./trilha/06_atributos/README.md) | `06_atributos` | `make conferir e=6` |
| 7 | [Reproduzir](./trilha/07_reproduzir/README.md) | `07_reproduzir` | `make conferir e=7` |
| 8 | [O código da IA](./trilha/08_codigo_da_ia/README.md) | `08_codigo_da_ia` | `make conferir e=8` |

Tempo estimado: de 4 a 6 horas. O ambiente guarda o seu progresso entre uma aula e outra.

---

## 🧭 Onde eu parei? Fiz certo?

```bash
make status          # onde eu parei?  o serviço e o resumo de cada etapa
make conferir e=3    # fiz certo?      uma etapa (aqui, a 3), campo a campo
```

A etapa **0** é o ambiente (prepara, não conta). As etapas **1 a 8** são a trilha e contam
na nota do passo a passo. Um ❌ sempre diz o que está diferente e dá uma dica.

> Quando há ❌, a última linha é `make: *** [...] Error 1`: é só o `make` avisando que a
> conferência não passou.

---

## 🚨 Chamados do dia a dia

Depois da trilha, vem o trabalho de verdade: alguém da empresa abre um chamado, e o
problema aparece **no seu ambiente**. São 9 chamados em três níveis: 🟢 Júnior (`j1` a `j3`),
🟡 Pleno (`p1` a `p3`) e 🔴 Sênior (`s1` a `s3`).

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados |
| `make cenario c=j1` | abre o chamado `j1` |
| `make dica c=j1` | a próxima dica (são 3) |
| `make conferir c=j1` | resolveu? sem estragar o resto? |
| `make cenario c=0` | desfaz os chamados abertos |

Cada chamado entrega um arquivo seu em `chamados/<c>.py`: você o corrige, roda com
`make rodar f=chamados/<c>.py` e confere. O problema está no seu código; mexer nos dados
da Liga não resolve, e a conferência percebe.

Para quem mantém o repositório: [como os chamados são feitos](./cenarios/README.md).

---

## 🚪 O que subiu

| Serviço | Endereço | Para quê |
|---|---|---|
| **JupyterLab** | http://localhost:9400 | onde você trabalha |

Os dados ficam em `dados/` (gerados na primeira vez, iguais em qualquer máquina): `clientes.csv`,
`pedidos.csv` e `pedidos_bruto.csv`. As suas respostas ficam em `respostas/`.

---

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos sobre Python, exploração e qualidade dos dados.

**Python e linguagens de programação**

- [Python  Programar Virou Quase uma Conversa](https://www.youtube.com/shorts/fLYaOSMTjXg)
- [Paradigmas de Programação  Imperativo, OO e Funcional](https://www.youtube.com/shorts/rmK3gbu-ymk)
- [Evolução das Linguagens de Programação  De Binário a Python](https://www.youtube.com/shorts/KqLuSJtyWAw)
- [Python vs Scala  Qual Linguagem Aprender em 2026](https://www.youtube.com/shorts/3NsRk4yxjJo)

**Explorar e enxergar os dados**

- [Como identificar padrões nos dados (com exemplo)](https://www.youtube.com/shorts/lvsWUj6fK7Y)
- [House Prices: entendendo a distribuição dos dados](https://www.youtube.com/shorts/rF3FS_5lBWg)
- [A VERDADE sobre Visualizações e Modelos de Dados!](https://www.youtube.com/shorts/ewjuzvpufPY)

**Dados confiáveis e reproduzíveis**

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA)
- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs)
- [Feature Store está mudando o jogo no Machine Learning](https://www.youtube.com/shorts/jC7NVm31doc)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas mais longas do Curso de Python do canal, para quem quer ir além da trilha.

**Python, passo a passo**

- [Python (1.10) - Comandos e funções importantes](https://www.youtube.com/watch?v=M9a9kLTjtw4)
- [Python (1.11) - Comandos e funções importantes (parte 2)](https://www.youtube.com/watch?v=ejx9GIEYm7Y)
- [Python (1.09) - IDE Jupyter](https://www.youtube.com/watch?v=IXY5UTl9W5s)
- [Python (1.20) - Classes e Objetos](https://www.youtube.com/watch?v=xvpxZWWON4w)
- [Python (1.23) - Manipulação de Arquivos](https://www.youtube.com/watch?v=gC1aINXOHoo)
- [Python (1.24) - Exceções](https://www.youtube.com/watch?v=oDRxmSYw0Zo)
- [Python (1.25) - Módulos e Pacotes](https://www.youtube.com/watch?v=dd0xaaw7bW0)

**A IA que age**

- [Capítulo 09 — A Era dos Agentes: Quando a Inteligência Aprendeu a Agir](https://medium.com/@aquino.vale/cap%C3%ADtulo-09-a-era-dos-agentes-quando-a-intelig%C3%AAncia-aprendeu-a-agir-57b36771e457) — artigo
- [A Revolução Silenciosa: Quando os Agentes de IA Começaram a Substituir os Humanos](https://medium.com/@aquino.vale/a-revolu%C3%A7%C3%A3o-silenciosa-quando-os-agentes-de-ia-come%C3%A7aram-a-substituir-os-humanos-fd6c409e56b8) — artigo

**Da análise à informação**

- [Capítulo 06 — A Era da Análise: Quando os Dados se Tornaram Território](https://medium.com/@aquino.vale/cap%C3%ADtulo-06-a-era-da-an%C3%A1lise-quando-os-dados-se-tornaram-territ%C3%B3rio-30b7c5f8585e) — artigo
- [Transformando dados em informação](https://medium.com/@aquino.vale/transformando-dados-em-informa%C3%A7%C3%A3o-393c8cb8298d) — artigo
<!-- videos:fim aprofundar -->

O canal: [@TalkSudoers](https://www.youtube.com/@TalkSudoers).

---

## 📚 Material de apoio

* [⌨️ Comandos](./docs/comandos.md) — todo `make` e o que ele faz
* [✅ Checklist do aluno](./docs/checklist.md)
* [🪟 Preparando o Windows](./docs/windows.md) — WSL2, Docker Desktop e `make`
* [📖 Glossário](./docs/glossario.md)
* [❓ FAQ](./docs/faq.md)
* [🏁 Desafios](./desafios/desafios.md)
* [🚨 Os chamados do dia a dia](./cenarios/README.md) — para quem mantém o repositório

---

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece em [trilha/01_python_para_analisar/README.md](./trilha/01_python_para_analisar/README.md)
