#!/usr/bin/env bash
# make conferir e=N - "fiz certo?"  Confere UMA etapa da trilha, item por item.
#   0 ambiente | 1 Python | 2 NumPy | 3 pandas | 4 limpar | 5 visualizar
#   6 atributos | 7 reproduzir | 8 codigo da IA
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

e="${1:-}"
case "$e" in
  [0-8]) ;;
  *)
    echo "uso: make conferir e=N   (N é a etapa, de 0 a 8)"
    echo "     0 ambiente | 1 Python | 2 NumPy | 3 pandas | 4 limpar | 5 visualizar | 6 atributos | 7 reproduzir | 8 código da IA"
    echo "     Para conferir um chamado: make conferir c=j1"
    exit 1 ;;
esac

exigir_no_ar || exit 1
estados="jupyter=$(saude jupyter)"
no_jupyter python -m liga.trilha conferir "$e" "$estados"
