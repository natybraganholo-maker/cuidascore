"""
testes/test_pontuacao.py — Testes automatizados com pytest
============================================================

CONCEITO CENTRAL deste projeto: testes automatizados

Por que testar?
- Você muda uma função e quebra outra sem perceber → teste pega
- Você entrega código com bug → teste pega antes
- Recrutador vê testes → sinal de profissionalismo real

Como o pytest funciona:
1. Você roda: pytest
2. Ele procura arquivos que começam com test_
3. Dentro, procura funções que começam com test_
4. Roda cada uma e verifica os assert
5. assert condição → se False, o teste FALHA (vermelho)
6. assert condição → se True, o teste PASSA (verde)

Estrutura AAA (padrão profissional):
- Arrange:  prepara os dados
- Act:      chama a função
- Assert:   verifica o resultado
"""

import pytest
from pontuacao import (
    calcular_pontuacao,
    classificar_pontuacao,
    calcular_percentual,
    pontuacao_maxima_possivel,
    identificar_alertas_criticos,
    respostas_validas,
    PERGUNTAS,
    ESCALA_RESPOSTA,
)
import pontuacao


# ═══════════════════════════════════════════════════════════════
# TESTES: calcular_pontuacao()
# ═══════════════════════════════════════════════════════════════

class TestCalcularPontuacao:
    """
    Agrupa todos os testes de calcular_pontuacao().
    Usar classes é opcional no pytest, mas organiza bem.
    """

    def test_dicionario_vazio_retorna_zero(self):
        # Arrange
        respostas = {}
        # Act
        resultado = calcular_pontuacao(respostas)
        # Assert
        assert resultado == 0.0

    def test_uma_resposta_sem_peso_especial(self):
        # tempo_proprio tem peso 1.0 → 1.0 × 3 = 3.0
        respostas = {"tempo_proprio": 3}
        resultado = calcular_pontuacao(respostas)
        assert resultado == 3.0

    def test_resposta_com_peso_alto(self):
        # exaustao tem peso 2.0 → 2.0 × 4 = 8.0
        respostas = {"exaustao": 4}
        resultado = calcular_pontuacao(respostas)
        assert resultado == 8.0

    def test_multiplas_respostas(self):
        # estresse: 1.5 × 2 = 3.0
        # exaustao: 2.0 × 2 = 4.0
        # total = 7.0
        respostas = {"estresse": 2, "exaustao": 2}
        resultado = calcular_pontuacao(respostas)
        assert resultado == 7.0

    def test_todas_respostas_zero(self):
        respostas = {p["id"]: 0 for p in PERGUNTAS}
        resultado = calcular_pontuacao(respostas)
        assert resultado == 0.0

    def test_todas_respostas_maximo(self):
        # Com todas no máximo (4), deve ser igual à pontuação máxima possível
        respostas = {p["id"]: 4 for p in PERGUNTAS}
        resultado = calcular_pontuacao(respostas)
        assert resultado == pontuacao_maxima_possivel()

    def test_resultado_e_float(self):
        respostas = {"tempo_proprio": 2}
        resultado = calcular_pontuacao(respostas)
        assert isinstance(resultado, float)

    def test_pontuacao_nunca_negativa(self):
        respostas = {p["id"]: 0 for p in PERGUNTAS}
        resultado = calcular_pontuacao(respostas)
        assert resultado >= 0


# ═══════════════════════════════════════════════════════════════
# TESTES: classificar_pontuacao()
# ═══════════════════════════════════════════════════════════════

class TestClassificarPontuacao:

    def test_zero_e_baixo(self):
        faixa = classificar_pontuacao(0)
        assert faixa["nivel"] == "Baixo"

    def test_limite_baixo(self):
        faixa = classificar_pontuacao(15.0)
        assert faixa["nivel"] == "Baixo"

    def test_acima_limite_baixo_e_moderado(self):
        faixa = classificar_pontuacao(15.1)
        assert faixa["nivel"] == "Moderado"

    def test_moderado(self):
        faixa = classificar_pontuacao(20.0)
        assert faixa["nivel"] == "Moderado"

    def test_alto(self):
        faixa = classificar_pontuacao(35.0)
        assert faixa["nivel"] == "Alto"

    def test_critico(self):
        faixa = classificar_pontuacao(50.0)
        assert faixa["nivel"] == "Crítico"

    def test_retorna_dicionario(self):
        faixa = classificar_pontuacao(10)
        assert isinstance(faixa, dict)

    def test_faixa_tem_chaves_obrigatorias(self):
        faixa = classificar_pontuacao(10)
        assert "nivel" in faixa
        assert "emoji" in faixa
        assert "recomendacao" in faixa

    def test_pontuacao_muito_alta_e_critico(self):
        # Mesmo com pontuação absurdamente alta, deve retornar Crítico
        faixa = classificar_pontuacao(9999)
        assert faixa["nivel"] == "Crítico"


# ═══════════════════════════════════════════════════════════════
# TESTES: calcular_percentual()
# ═══════════════════════════════════════════════════════════════

class TestCalcularPercentual:

    def test_zero_retorna_zero_porcento(self):
        resultado = calcular_percentual(0)
        assert resultado == 0.0

    def test_maximo_retorna_cem_porcento(self):
        maximo = pontuacao_maxima_possivel()
        resultado = calcular_percentual(maximo)
        assert resultado == 100.0

    def test_resultado_entre_zero_e_cem(self):
        resultado = calcular_percentual(20.0)
        assert 0.0 <= resultado <= 100.0

    def test_retorna_float(self):
        resultado = calcular_percentual(10)
        assert isinstance(resultado, float)


# ═══════════════════════════════════════════════════════════════
# TESTES: respostas_validas()
# ═══════════════════════════════════════════════════════════════

class TestRespostasValidas:

    def test_dicionario_valido(self):
        respostas = {"estresse": 2, "exaustao": 3}
        assert respostas_validas(respostas) is True

    def test_dicionario_vazio_e_valido(self):
        # Dicionário vazio é tecnicamente válido (nenhuma resposta inválida)
        assert respostas_validas({}) is True

    def test_valor_acima_de_quatro_invalido(self):
        respostas = {"estresse": 5}  # máximo é 4
        assert respostas_validas(respostas) is False

    def test_valor_negativo_invalido(self):
        respostas = {"estresse": -1}
        assert respostas_validas(respostas) is False

    def test_id_inexistente_invalido(self):
        respostas = {"pergunta_que_nao_existe": 2}
        assert respostas_validas(respostas) is False

    def test_none_invalido(self):
        assert respostas_validas(None) is False

    def test_lista_invalida(self):
        assert respostas_validas([1, 2, 3]) is False

    def test_string_invalida(self):
        assert respostas_validas("estresse: 2") is False

    def test_valor_float_invalido(self):
        respostas = {"estresse": 2.5}  # deve ser int
        assert respostas_validas(respostas) is False

    def test_valor_zero_valido(self):
        respostas = {"estresse": 0}
        assert respostas_validas(respostas) is True

    def test_valor_quatro_valido(self):
        respostas = {"estresse": 4}
        assert respostas_validas(respostas) is True


# ═══════════════════════════════════════════════════════════════
# TESTES: identificar_alertas_criticos()
# ═══════════════════════════════════════════════════════════════

class TestIdentificarAlertas:

    def test_sem_respostas_sem_alertas(self):
        alertas = identificar_alertas_criticos({})
        assert alertas == []

    def test_respostas_baixas_sem_alertas(self):
        # Todas abaixo de 3 → sem alerta
        respostas = {p["id"]: 2 for p in PERGUNTAS}
        alertas = identificar_alertas_criticos(respostas)
        assert alertas == []

    def test_exaustao_alta_gera_alerta(self):
        # exaustao: peso 2.0, valor 3 → deve gerar alerta
        respostas = {"exaustao": 3}
        alertas = identificar_alertas_criticos(respostas)
        assert len(alertas) == 1

    def test_multiplos_alertas(self):
        respostas = {
            "exaustao": 4,    # peso 2.0 → alerta
            "estresse": 3,    # peso 1.5 → alerta
            "saude_propria": 3,  # peso 1.5 → alerta
        }
        alertas = identificar_alertas_criticos(respostas)
        assert len(alertas) == 3

    def test_alertas_ordenados_por_peso(self):
        respostas = {
            "estresse": 3,    # peso 1.5
            "exaustao": 3,    # peso 2.0 → deve vir primeiro
        }
        alertas = identificar_alertas_criticos(respostas)
        assert alertas[0]["peso"] >= alertas[-1]["peso"]

    def test_alerta_tem_chaves_corretas(self):
        respostas = {"exaustao": 4}
        alertas = identificar_alertas_criticos(respostas)
        alerta = alertas[0]
        assert "pergunta" in alerta
        assert "valor" in alerta
        assert "descricao_valor" in alerta


# ═══════════════════════════════════════════════════════════════
# TESTES DE INTEGRAÇÃO — testam o fluxo completo
# ═══════════════════════════════════════════════════════════════

class TestIntegracao:
    """
    Testes de integração verificam que as funções funcionam
    corretamente quando usadas juntas (fluxo real do app).
    """

    def test_fluxo_completo_baixo(self):
        """Cuidador tranquilo → pontuação baixa → nível Baixo."""
        respostas = {p["id"]: 0 for p in PERGUNTAS}
        pontuacao = calcular_pontuacao(respostas)
        faixa = classificar_pontuacao(pontuacao)
        percentual = calcular_percentual(pontuacao)

        assert faixa["nivel"] == "Baixo"
        assert percentual == 0.0

    def test_fluxo_completo_critico(self):
        """Cuidador em colapso → pontuação máxima → nível Alto ou Crítico."""
        respostas = {p["id"]: 4 for p in PERGUNTAS}
        pontuacao = calcular_pontuacao(respostas)
        faixa = classificar_pontuacao(pontuacao)
        percentual = calcular_percentual(pontuacao)

        assert faixa["nivel"] in ("Alto", "Crítico")
        assert percentual == 100.0

    def test_consistencia_pontuacao_e_percentual(self):
        """Pontuação maior sempre resulta em percentual maior."""
        respostas_leve  = {p["id"]: 1 for p in PERGUNTAS}
        respostas_grave = {p["id"]: 3 for p in PERGUNTAS}

        pont_leve  = calcular_pontuacao(respostas_leve)
        pont_grave = calcular_pontuacao(respostas_grave)

        perc_leve  = calcular_percentual(pont_leve)
        perc_grave = calcular_percentual(pont_grave)

        assert pont_grave > pont_leve
        assert perc_grave > perc_leve
