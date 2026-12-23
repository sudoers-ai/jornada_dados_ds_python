# -*- coding: utf-8 -*-
"""
Onde eu parei? Fiz certo?

    python -m liga.trilha status        -> make status
    python -m liga.trilha conferir N     -> make conferir e=N  (N de 0 a 8)

A etapa 0 e o ambiente (prepara, nao conta). As etapas 1 a 8 sao a trilha e
contam na nota do passo a passo. Os dois comandos so LEEM: nao mexem no seu
trabalho.
"""
import csv
import glob
import os
import sys
import urllib.request

from liga import referencia
from liga.conferir import PASTA, TITULO, conferiu, examinar
from liga.dados import A, C, F, N, R, RAIZ, V

SERVICOS = ("jupyter",)
DESAFIOS = "desafios/desafios.md"
PORTA_JUPYTER = os.getenv("PORTA_JUPYTER") or "9400"
JUPYTER = "http://localhost:%s" % PORTA_JUPYTER
DADOS = os.path.join(RAIZ, "dados")
ESPERADO_LINHAS = {"clientes.csv": 500, "pedidos.csv": 5000}

CURTO = {0: "ambiente", 1: "Python", 2: "NumPy", 3: "pandas", 4: "limpar",
         5: "visualizar", 6: "atributos", 7: "reproduzir", 8: "codigo da IA"}
ULTIMA = 8
falhas = avisos = 0


def passou(t):
    print("  %s✅%s %s" % (V, F, t))


def falhou(t, itens=1):
    global falhas
    falhas += itens
    print("  %s❌%s %s" % (R, F, t))


def nota(*linhas):
    for l in linhas:
        print("  %s%s%s" % (C, l, F))


def roteiro(n):
    if n == 0:
        return "README.md"
    return "%s/README.md" % PASTA.get(n, "trilha")


def notebook(n):
    achados = sorted(glob.glob(os.path.join(RAIZ, "notebooks", "%02d_*.ipynb" % n)))
    return achados[0] if achados else None


def jupyter_responde():
    try:
        with urllib.request.urlopen("http://localhost:8888/api", timeout=5) as r:
            return r.status == 200
    except Exception:          # noqa: BLE001
        return False


def linhas_csv(nome):
    caminho = os.path.join(DADOS, nome)
    if not os.path.isfile(caminho):
        return None
    with open(caminho, encoding="utf-8") as f:
        return sum(1 for _ in csv.reader(f)) - 1


def dados_ok():
    for nome, esperado in ESPERADO_LINHAS.items():
        if linhas_csv(nome) != esperado:
            return False
    return os.path.isfile(os.path.join(DADOS, "pedidos_bruto.csv"))


# ------------------------------------------------------- make conferir e=N
def etapa0(estados):
    if estados:
        if all(estados.get(s) == "healthy" for s in SERVICOS):
            passou("o servico jupyter esta pronto (healthy)")
        else:
            for s in SERVICOS:
                e = estados.get(s, "ausente")
                if e != "healthy":
                    falhou("o servico %s nao esta pronto (%s). Rode make subir" % (s, e))
    if jupyter_responde():
        passou("JupyterLab responde: %s" % JUPYTER)
    elif not estados or estados.get("jupyter") == "healthy":
        falhou("o JupyterLab nao respondeu (make logs; se precisar, make consertar)")

    n_cli, n_ped = linhas_csv("clientes.csv"), linhas_csv("pedidos.csv")
    if dados_ok():
        passou("os dados estao gerados: %d clientes e %d pedidos em dados/" % (n_cli, n_ped))
    else:
        falhou("os dados nao estao em dados/ (ou estao incompletos): rode make subir, "
               "que gera clientes.csv, pedidos.csv e pedidos_bruto.csv")

    achados = [n for n in range(1, ULTIMA + 1) if notebook(n)]
    if len(achados) == ULTIMA:
        passou("os %d notebooks da trilha estao na pasta notebooks/" % ULTIMA)
    else:
        faltam = ["notebooks/%s.ipynb" % PASTA[n].split("/")[1]
                  for n in range(1, ULTIMA + 1) if n not in achados]
        falhou("falta(m) %s (recupere só o que falta, sem mexer no resto: git checkout -- %s)"
               % (", ".join(faltam), " ".join(faltam)))


def etapa_normal(n):
    global falhas
    linhas, pend = examinar(n)
    falhas += len(pend)
    print("\n".join(linhas))
    if pend:
        print()
        nota("A secao \"Sua vez\" do roteiro (%s) diz o que calcular e gravar." % roteiro(n),
             "🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo "
             "resolve. Leia o «FAQ» do curso, rode make conferir e=%d para ver o que falta e peça "
             "ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado "
             "ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde "
             "com uma dica enigmática, nunca com a resposta pronta." % n)


def cmd_conferir(n, estados):
    print()
    rot = roteiro(n)
    nome = "Ambiente" if n == 0 else TITULO[n]
    print("%sConferindo a etapa %d - %s%s (%s)" % (N, n, nome, F, rot))
    print()
    if n == 0:
        etapa0(estados)
    else:
        etapa_normal(n)
    seguinte = roteiro(n + 1) if n < ULTIMA else DESAFIOS
    print()
    if falhas:
        print("%s%d %s a corrigir.%s O texto de cada ❌ diz como resolver. Roteiro: %s"
              % (R, falhas, "item" if falhas == 1 else "itens", F, rot))
        print()
        return 1
    print("%s✅ Etapa %d conferida.%s Roteiro seguinte: %s" % (V, n, F, seguinte))
    print()
    return 0


# ------------------------------------------------------------- make status
def marca(feito):
    return "%s✅%s" % (V, F) if feito else "%s⬜%s" % (C, F)


def cmd_status():
    if not jupyter_responde():
        print("  %sO JupyterLab precisa responder para mostrar as etapas (make conferir e=0 diz o motivo).%s"
              % (A, F))
        print()
        return 0

    carregado = dados_ok()
    print("  %s0 %-14s%s  %s %s   %s %s" % (
        N, CURTO[0], F, marca(carregado), "dados gerados" if carregado else "dados a gerar (make subir)",
        marca(True), "JupyterLab responde"))

    if not carregado:
        print()
        print("  %s➡️  Os dados ainda nao foram gerados.%s Rode make subir e, depois, make status." % (N, F))
        print()
        return 0

    feita = {}
    for n in range(1, ULTIMA + 1):
        feita[n] = conferiu(n)
        _, pend = examinar(n)
        if feita[n]:
            est = "%s✅ conferida%s" % (V, F)
        elif pend and os.path.isfile(os.path.join(RAIZ, "respostas", "respostas.json")):
            est = "%s⬜ a fazer%s" % (C, F)
        else:
            est = "%s⬜ a fazer%s" % (C, F)
        print("  %s%d %-14s%s  %s" % (N, n, CURTO[n], F, est))
    print()

    proxima = next((n for n in range(1, ULTIMA + 1) if not feita[n]), None)
    if proxima is None:
        print("  %s🏁 Trilha concluida.%s Agora sao os desafios: %s" % (V, F, DESAFIOS))
    else:
        print("  %s➡️  Continue na etapa %d - %s%s" % (N, proxima, TITULO[proxima], F))
        print("     roteiro:  %s" % roteiro(proxima))
        print("     notebook: %s   (no JupyterLab: %s)"
              % (os.path.basename(notebook(proxima) or "-"), JUPYTER))
    print("  %sO detalhe de uma etapa, item por item: make conferir e=%d   (de 0 a %d)%s"
          % (C, proxima if proxima is not None else ULTIMA, ULTIMA, F))
    print()
    return 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["status"]:
        return cmd_status()
    if args[:1] == ["conferir"] and len(args) >= 2 and args[1].isdigit() and int(args[1]) <= ULTIMA:
        estados = dict(p.split("=", 1) for p in args[2].split(",")) if len(args) > 2 and args[2] else {}
        return cmd_conferir(int(args[1]), estados)
    print("uso: python -m liga.trilha status | conferir N   (N de 0 a %d)" % ULTIMA)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
