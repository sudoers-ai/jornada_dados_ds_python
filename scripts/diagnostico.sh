#!/usr/bin/env bash
# Junta, num relatorio so, tudo que o instrutor precisa para te ajudar.
set -uo pipefail
linha() { echo; echo "==================== $1 ===================="; }

linha "sistema"
uname -a
docker --version 2>&1
docker compose version 2>&1
make --version 2>&1 | head -1
echo "memoria do Docker: $(( $(docker info --format '{{.MemTotal}}' 2>/dev/null || echo 0) / 1024 / 1024 )) MB"
echo "pasta: $(pwd)"

linha "arquivo .env"
[ -f .env ] && cat .env || echo "(sem .env - usando os padroes)"

linha "containers"
docker ps -a --filter "name=ds_python_" --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'

linha "dados gerados"
ls -la dados 2>&1 | head -10

linha "onde o aluno esta na trilha (make status)"
bash scripts/status.sh 2>&1 | sed 's/\x1b\[[0-9;]*m//g'

linha "ultimas linhas do log"
docker logs --tail 20 ds_python_jupyter 2>&1
