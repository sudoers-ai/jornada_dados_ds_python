# -*- coding: utf-8 -*-
"""
Confere se a documentacao e os notebooks dizem a MESMA coisa. Roda sem Docker:

    python tests/conferir_docs.py

O que e conferido:
  1. todo link relativo e toda imagem citada nos .md e nos notebooks existe;
  2. todo 'make <alvo>' citado existe no Makefile;
  3. todo 'e=<etapa>' citado e uma etapa (0 a 8) e todo 'c=<chamado>' e conhecido;
  4. cada roteiro de etapa (trilha/) tem a secao "Sua vez" e o seu 'make conferir e=N';
  5. os notebooks estao em dia com as fontes em scripts/notebooks/;
  6. os notebooks estao SEM saida (o aluno os recebe limpos);
  7. nenhum arquivo nem alvo do Makefile de gabarito (ele fica so no privado).
"""
import glob
import json
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "node_modules", ".ipynb_checkpoints", "dados", "respostas",
           "analise", "chamados", "cenarios_dados", "__pycache__"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def textos():
    for md in arquivos(".md"):
        yield md, ler(md)
    for nb in arquivos(".ipynb"):
        cel = json.loads(ler(nb))["cells"]
        yield nb, "\n".join("".join(c["source"]) for c in cel if c["cell_type"] == "markdown")


# 1. links e imagens -------------------------------------------------------
n_links = 0
for arq, texto in textos():
    sem_codigo = re.sub(r"\x60\x60\x60.*?\x60\x60\x60", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2 e 3. comandos make, etapas e chamados ----------------------------------
_mk = ler("Makefile") + ("\n" + ler("liga.mk") if os.path.exists(os.path.join(RAIZ, "liga.mk")) else "")
alvos_make = set(re.findall(r"^([a-zA-Z0-9_-]+):", _mk, re.M))
etapas_ok = {str(n) for n in range(0, 9)} | {"N"}
chamados_ok = set(d for d in os.listdir(os.path.join(RAIZ, "cenarios"))
                  if os.path.isdir(os.path.join(RAIZ, "cenarios", d))) | {"j1", "0"}
n_make = 0
for arq, texto in textos():
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n\x60|]*)", texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: 'make %s' nao existe no Makefile" % (arq, alvo))
        for e in re.findall(r"\be=(\w+)", resto):
            if e not in etapas_ok:
                erros.append("%s: 'make %s e=%s': a trilha vai de 0 a 8" % (arq, alvo, e))
        for c in re.findall(r"\bc=([a-z0-9]+)", resto):
            if c not in chamados_ok:
                erros.append("%s: 'make %s c=%s': chamado desconhecido" % (arq, alvo, c))

# 4. cada roteiro de etapa tem "Sua vez" e o seu make conferir -------------
n_rot = 0
for n in range(1, 9):
    achados = sorted(glob.glob(os.path.join(RAIZ, "trilha", "%02d_*" % n, "README.md")))
    if not achados:
        erros.append("falta o roteiro da etapa %d em trilha/%02d_*/README.md" % (n, n))
        continue
    n_rot += 1
    texto = ler(os.path.relpath(achados[0], RAIZ))
    if "Sua vez" not in texto:
        erros.append("%s: sem a secao 'Sua vez'" % os.path.relpath(achados[0], RAIZ))
    if ("make conferir e=%d" % n) not in texto:
        erros.append("%s: nao cita 'make conferir e=%d'" % (os.path.relpath(achados[0], RAIZ), n))

# 5. notebooks em dia com as fontes ----------------------------------------
n_nb = 0
for fonte in sorted(arquivos(".txt")):
    if not fonte.startswith(os.path.join("scripts", "notebooks")):
        continue
    nb = os.path.join("notebooks", os.path.basename(fonte).replace(".txt", ".ipynb"))
    n_nb += 1
    if not os.path.exists(os.path.join(RAIZ, nb)):
        erros.append("%s: falta o notebook (rode make notebooks)" % nb)
        continue
    blocos = [b.strip() for b in re.split(r"^=== \w+\n", ler(fonte), flags=re.M)[1:]]
    cel = ["".join(c["source"]).strip() for c in json.loads(ler(nb))["cells"]]
    for bloco in blocos:
        if bloco not in cel:
            erros.append("%s: desatualizado em relacao a %s (rode make notebooks)" % (nb, fonte))
            break

# 6. notebooks sem saida ----------------------------------------------------
for nb in sorted(arquivos(".ipynb")):
    if not nb.startswith("notebooks" + os.sep):
        continue
    rodadas = [c for c in json.loads(ler(nb))["cells"]
               if c["cell_type"] == "code" and (c.get("execution_count") or c.get("outputs"))]
    if rodadas:
        erros.append("%s: tem %d celula(s) com saida. O aluno recebe os notebooks limpos: "
                     "rode make notebooks" % (nb, len(rodadas)))

# gabarito: a resposta das etapas fica so no repositorio privado ------------
for raiz, pastas, nomes in os.walk(RAIZ):
    pastas[:] = [p for p in pastas if p not in (".git", "saida", "__pycache__", ".ipynb_checkpoints")]
    for n in pastas + nomes:
        if n.lower().startswith("gabarito"):
            erros.append("%s: gabarito no repositorio publico (ele fica so no privado)"
                         % os.path.relpath(os.path.join(raiz, n), RAIZ))
for mk in ("Makefile", "liga.mk"):
    if os.path.exists(os.path.join(RAIZ, mk)):
        with open(os.path.join(RAIZ, mk), encoding="utf-8") as fh:
            if re.search(r"^gabarito[a-zA-Z0-9_-]*:", fh.read(), re.M):
                erros.append("%s: o alvo make gabarito voltou (o gabarito fica so no privado)" % mk)

# quem travou e mandado a uma secao de ajuda que existe ---------------------
_titulos, _citados = set(), []
for _raiz, _pastas, _nomes in os.walk(RAIZ):
    _pastas[:] = [p for p in _pastas if p not in {".git", "__pycache__", "saida", "node_modules", ".ipynb_checkpoints"}]
    for _n in _nomes:
        if not _n.endswith((".md", ".py", ".sh")) or _n == "conferir_docs.py":
            continue
        with open(os.path.join(_raiz, _n), encoding="utf-8", errors="replace") as _fh:
            _txt = _fh.read()
        if _n.endswith(".md"):
            _titulos.update(re.sub(r"^\W+", "", t).strip() for t in re.findall(r"^#+[ \t]+(.+)$", _txt, re.M))
        for _s in re.findall(r"Leia\s+o\s+«([^»]+)»\s+d[ao]\s+(?:etapa|curso),", _txt):
            _citados.append((os.path.relpath(os.path.join(_raiz, _n), RAIZ), _s))
for _arq, _s in _citados:
    if _s not in _titulos:
        erros.append("%s: manda ler o «%s», e nenhuma secao tem esse titulo" % (_arq, _s))

print("links: %d   comandos make: %d   roteiros: %d   notebooks: %d" % (n_links, n_make, n_rot, n_nb))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentacao e notebooks consistentes.%s" % (V, F))
