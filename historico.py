"""
historico.py — Persistência e evolução histórica
==================================================
Salva cada resultado e permite acompanhar a evolução
do nível de sobrecarga ao longo do tempo.
"""

import json
import os
from datetime import datetime
from pontuacao import classificar_pontuacao

PASTA_DADOS = os.path.join(os.path.dirname(__file__), "dados")
ARQUIVO = os.path.join(PASTA_DADOS, "historico.json")


def garantir_pasta():
    if not os.path.exists(PASTA_DADOS):
        os.makedirs(PASTA_DADOS)


def carregar_historico():
    garantir_pasta()
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def salvar_resultado(resultado):
    historico = carregar_historico()
    historico.append(resultado)
    garantir_pasta()
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(historico, f, indent=2, ensure_ascii=False)


def mostrar_evolucao():
    historico = carregar_historico()

    print()
    print("─" * 56)
    print("  📈  EVOLUÇÃO HISTÓRICA")
    print("─" * 56)

    if not historico:
        print("\n  Nenhum registro ainda.\n")
        print("─" * 56)
        return

    print(f"\n  {len(historico)} avaliação(ões) registrada(s):\n")

    ICONES = {"Baixo": "🟢", "Moderado": "🟡", "Alto": "🟠", "Crítico": "🔴"}

    for reg in historico[-10:]:
        icone = ICONES.get(reg["nivel"], "⚪")
        print(f"  {icone}  {reg['data']}  {reg['nivel']:<10}  {reg['pontuacao']:.1f} pts")

    if len(historico) >= 2:
        primeira = historico[0]["pontuacao"]
        ultima   = historico[-1]["pontuacao"]
        diferenca = ultima - primeira

        print()
        if diferenca < -2:
            print("  ↓ Sobrecarga reduzindo em relação ao início. ✓")
        elif diferenca > 2:
            print("  ↑ Sobrecarga aumentando. Considere buscar apoio.")
        else:
            print("  → Nível estável ao longo do tempo.")

    print()
    print("─" * 56)
