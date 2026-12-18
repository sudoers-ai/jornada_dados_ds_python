# ==========================================================================
# Liga Sudoers - Python para Ciencia de Dados - atalhos
#
#   make ajuda      lista tudo
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (o servico e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter

export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_JUPYTER

# --- familia de imagens e momento dos dados (peca comum: nao editar liga.mk) ---
# Este curso le arquivos (nao tem banco): o "banco" do liga.mk e o servico de
# uso unico liga-dados, que regera dados/ no restaurar-momento; e o momento
# instalado vem do arquivo dados/MOMENTO.json.
LIGA_SERVICO_BANCO := liga-dados
LIGA_CMD_MOMENTO    = sed -n 's/.*"momento"[^"]*"\([^"]*\)".*/\1/p' dados/MOMENTO.json 2>/dev/null
include liga.mk

.PHONY: guarda-apagar ajuda verificar subir gerar status derruba limpar logs consertar diagnostico \
        jupyter conferir progresso gabarito refazer rodar \
        cenario dica cenarios notebooks testar-trilha testar-cenarios testar-docs \
        testar-sem-solucao testar-com-solucao

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Python para Ciencia de Dados"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 Python, 2 NumPy, 3 pandas,"
	@echo "  4 limpar, 5 visualizar, 6 atributos, 7 reproduzir, 8 codigo da IA"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, porta e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso  ## sobe o JupyterLab e gera os dados na primeira vez
	$(DC) up -d jupyter
	@echo "aguardando o container ficar pronto..."
	@bash scripts/esperar.sh
	@$(MAKE) --no-print-directory gerar
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$${PORTA_JUPYTER:-9400}"
	@echo "  Primeira vez? Continue em trilha/01_python_para_analisar/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

gerar:       ## gera os dados em dados/ (so se ainda nao existirem)
	@bash scripts/esperar.sh
	@if [ -f dados/manifesto.json ]; then \
	   echo "  dados/ ja gerados (iguais em qualquer maquina). Para refazer: rm -rf dados && make gerar"; \
	 else \
	   $(NO_JUPYTER) python gerador/gerar_dados.py --saida dados; \
	 fi

status:      ## onde eu parei? o servico e o resumo de cada etapa
	@bash scripts/status.sh

derruba:     ## para o container (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA os containers (notebooks e respostas ficam)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs do JupyterLab
	$(DC) logs -f jupyter

consertar:   ## recria o container (NAO apaga os dados)
	$(DC) up -d --force-recreate jupyter
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:$${PORTA_JUPYTER:-9400}"

rodar:       ## roda um arquivo .py no container, como no notebook (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=chamados/j1.py" && exit 1)
	@$(NO_JUPYTER) python "$(f)"

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=3) ou um chamado (c=j1)
	@if [ -n "$(e)" ]; then \
	   bash scripts/conferir.sh "$(e)"; \
	 elif [ -n "$(c)" ]; then \
	   bash scripts/cenario.sh conferir "$(c)"; \
	 else \
	   echo "uso: make conferir e=N  (etapa 0 a 8)  ou  make conferir c=j1  (chamado)"; exit 1; \
	 fi

progresso:   ## o seu placar: o que ja esta conferido na trilha
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -m liga.progresso

gabarito:    ## grava a resposta pronta de uma etapa (make gabarito e=3)
	@test -n "$(e)" || (echo "uso: make gabarito e=N   (N de 1 a 8)" && exit 1)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -m liga.gabarito $(e)

refazer:     ## apaga a sua resposta de uma etapa para refazer (make refazer e=3)
	@test -n "$(e)" || (echo "uso: make refazer e=N" && exit 1)
	@$(NO_JUPYTER) python -c "import json,os; p='respostas/respostas.json'; d=json.load(open(p)) if os.path.isfile(p) else {}; d.pop('$(e)',None); json.dump(d, open(p,'w'), ensure_ascii=False, indent=2)" && echo "resposta da etapa $(e) apagada."

# ---------------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

# ---------------------------------------------------------------- manutencao
notebooks:   ## (manutencao) gera notebooks/*.ipynb a partir de scripts/notebooks/*.txt
	@$(NO_JUPYTER) python scripts/gerar_notebooks.py

testar-trilha: ## (manutencao) executa todos os notebooks, em ordem, e confere
	@$(NO_JUPYTER) python tests/testar_trilha.py $(args)

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

testar-docs: ## (manutencao) confere links, comandos, notebooks e a familia de imagens
	@$(NO_JUPYTER) python tests/conferir_docs.py
	@python3 checar_familia.py .
	@$(MAKE) --no-print-directory conferir-videos

# Guarda: a prova publica apaga e refaz o seu trabalho (respostas/, analise/, chamados/ e cenarios_dados/) para testar do zero.
# So roda no CI (CI=true) ou com SIM=1; sem isso explica e sai sem apagar nada.
guarda-apagar:
	@if [ "$${CI:-}" = "true" ] || [ "$(SIM)" = "1" ]; then exit 0; fi; \
	  echo "Esta prova apaga e refaz respostas/, analise/, chamados/ e cenarios_dados/."; \
	  echo "Nada foi apagado. Rode só numa cópia de teste, com SIM=1 (make testar-sem-solucao SIM=1)."; \
	  exit 1

testar-sem-solucao: guarda-apagar subir ## (prova publica) etapas e chamados reprovam sem solucao + docs
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_sem_solucao.py
	@$(MAKE) --no-print-directory testar-cenarios
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova privada) aplica SOLUCOES=<pasta>: solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || { echo "uso: make testar-com-solucao SOLUCOES=<pasta>"; exit 1; }
	@test -d "$(SOLUCOES)" || { echo "A pasta de soluções não existe: $(SOLUCOES)"; exit 1; }
	@$(MAKE) --no-print-directory testar-trilha
	@$(MAKE) --no-print-directory testar-cenarios s=$(SOLUCOES)
	@$(MAKE) --no-print-directory testar-docs
