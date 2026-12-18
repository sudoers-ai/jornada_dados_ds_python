#!/usr/bin/env bash
# make status - "onde eu parei?"  Mostra o servico e o resumo de cada etapa.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

if ! docker info >/dev/null 2>&1; then
  echo; echo -e "  ${R}❌${F} O Docker não está respondendo. Ele está aberto? (make verificar)"; echo; exit 1
fi

echo
case "$(saude jupyter)" in
  healthy)  bola="${V}●${F}"; pronto=1 ;;
  starting) bola="${A}●${F}"; pronto=0 ;;
  ausente)  bola="${C}○${F}"; pronto=0 ;;
  *)        bola="${R}●${F}"; pronto=0 ;;
esac
echo -e "  ${N}serviço${F}  $bola jupyter"
if [ "$pronto" != 1 ]; then
  echo -e "   ${C}● verde: pronto   ● amarelo: iniciando (espere e rode de novo)   ● vermelho: parado   ○ não criado${F}"
  echo -e "   ${C}Parado ou não criado? Rode make subir.${F}"
  echo; exit 0
fi
echo
no_jupyter python -m liga.trilha status
