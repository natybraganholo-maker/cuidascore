"""
main.py — Interface do CuidaScore
===================================
Projeto 4 do portfólio: cuidado de idosos

O app em si é simples — o destaque deste projeto são os testes.
Aqui a interface coleta respostas e chama as funções de pontuacao.py
"""

from datetime import datetime
from pontuacao import (
    PERGUNTAS, ESCALA_RESPOSTA,
    calcular_pontuacao, classificar_pontuacao,
    calcular_percentual, identificar_alertas_criticos,
    respostas_validas,
)
from historico import salvar_resultado, carregar_historico, mostrar_evolucao


def linha():
    print("─" * 56)

def cabecalho(titulo):
    print()
    linha()
    print(f"  🧠  {titulo}")
    linha()

def menu_principal():
    cabecalho("CuidaScore — Avaliação de Sobrecarga do Cuidador")
    print()
    print("  1.  Responder questionário")
    print("  2.  Ver último resultado")
    print("  3.  Ver evolução histórica")
    print("  4.  Sair")
    print()
    linha()

    while True:
        opcao = input("  Escolha [1-4]: ").strip()
        if opcao in ("1", "2", "3", "4"):
            return opcao
        print("  ⚠  Digite um número de 1 a 4.")


# ─── Questionário ────────────────────────────────────────────────────────────

def aplicar_questionario():
    """
    Exibe cada pergunta e coleta a resposta do cuidador.
    Retorna dicionário de respostas.
    """
    cabecalho("Questionário de Sobrecarga")

    print()
    print("  Este questionário avalia seu nível de sobrecarga")
    print("  como cuidador. Responda com honestidade — os")
    print("  resultados são apenas para você.\n")
    linha()
    print()

    respostas = {}

    for i, pergunta in enumerate(PERGUNTAS, start=1):
        print(f"  [{i}/{len(PERGUNTAS)}] {pergunta['texto']}\n")

        for valor, descricao in ESCALA_RESPOSTA.items():
            print(f"    {valor} — {descricao}")

        while True:
            resposta = input("\n  Sua resposta [0-4]: ").strip()
            try:
                valor_int = int(resposta)
                if 0 <= valor_int <= 4:
                    respostas[pergunta["id"]] = valor_int
                    break
                else:
                    print("  ⚠  Digite um número entre 0 e 4.")
            except ValueError:
                print("  ⚠  Digite apenas um número.")

        print()

    return respostas


def exibir_resultado(respostas):
    """Calcula e exibe o resultado completo do questionário."""
    pontuacao  = calcular_pontuacao(respostas)
    faixa      = classificar_pontuacao(pontuacao)
    percentual = calcular_percentual(pontuacao)
    alertas    = identificar_alertas_criticos(respostas)

    print()
    linha()
    print("  RESULTADO\n")
    print(f"  {faixa['emoji']}  Nível: {faixa['nivel']}")
    print(f"  📊  Pontuação: {pontuacao:.1f} ({percentual:.0f}% do máximo)")
    print(f"  📋  {faixa['descricao']}")
    print()
    print(f"  💡  {faixa['recomendacao']}")

    if alertas:
        print()
        print("  Pontos de atenção específicos:\n")
        for alerta in alertas:
            print(f"  • {alerta['descricao_valor']}: {alerta['pergunta'][:60]}...")

    linha()
    return pontuacao, faixa


# ─── Ponto de entrada ───────────────────────────────────────────────────────

def main():
    while True:
        opcao = menu_principal()

        if opcao == "1":
            respostas = aplicar_questionario()
            pontuacao, faixa = exibir_resultado(respostas)

            salvar_resultado({
                "data":       datetime.now().strftime("%Y-%m-%d"),
                "hora":       datetime.now().strftime("%H:%M"),
                "pontuacao":  pontuacao,
                "nivel":      faixa["nivel"],
                "respostas":  respostas,
            })
            print(f"\n  ✓ Resultado salvo.\n")

        elif opcao == "2":
            historico = carregar_historico()
            if not historico:
                print("\n  Nenhum resultado registrado ainda.\n")
            else:
                ultimo = historico[-1]
                faixa = classificar_pontuacao(ultimo["pontuacao"])
                print()
                linha()
                print(f"  Último resultado: {ultimo['data']} às {ultimo['hora']}")
                print(f"  {faixa['emoji']}  {ultimo['nivel']} — {ultimo['pontuacao']:.1f} pontos")
                linha()

        elif opcao == "3":
            mostrar_evolucao()

        elif opcao == "4":
            print("\n  Cuide de quem cuida. 💙\n")
            break

        input("  [Enter para continuar]")


if __name__ == "__main__":
    main()
