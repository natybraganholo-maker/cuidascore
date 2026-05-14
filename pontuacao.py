"""
pontuacao.py — Lógica de pontuação do questionário
====================================================
Projeto 4 do portfólio: cuidado de idosos

Este módulo é o CORAÇÃO do projeto e o mais importante
para aprender testes. Por quê?

Regra de ouro dos testes:
Funções puras (entrada → saída, sem efeitos colaterais)
são as mais fáceis e importantes de testar.

Todas as funções aqui recebem dados e retornam resultados
sem salvar arquivos, sem input(), sem print() — isso as
torna 100% testáveis.

Conceitos novos:
- Funções puras (sem efeitos colaterais)
- Dicionários como estrutura de configuração
- Cálculo com pesos diferentes por pergunta
- Classificação por faixas de pontuação
"""

# ─── Questionário baseado na Escala Zarit ───────────────────────────────────
# A Escala Zarit é um instrumento clínico validado internacionalmente
# para medir a sobrecarga de cuidadores. Usamos uma versão simplificada.
#
# Cada pergunta tem:
# - id:      identificador único
# - texto:   a pergunta exibida ao cuidador
# - peso:    multiplicador (perguntas mais críticas valem mais)

PERGUNTAS = [
    {
        "id": "tempo_proprio",
        "texto": "Você sente que não tem tempo suficiente para si mesmo por causa dos cuidados?",
        "peso": 1.0,
    },
    {
        "id": "estresse",
        "texto": "Você se sente estressado ao cuidar do seu familiar e também tentar cumprir outras responsabilidades?",
        "peso": 1.5,
    },
    {
        "id": "saude_propria",
        "texto": "Você sente que sua saúde tem sido afetada por causa dos cuidados?",
        "peso": 1.5,
    },
    {
        "id": "privacidade",
        "texto": "Você sente que perdeu o controle sobre sua vida desde que começou a cuidar?",
        "peso": 1.0,
    },
    {
        "id": "incerteza",
        "texto": "Você se sente inseguro sobre o que fazer pelo seu familiar?",
        "peso": 0.5,
    },
    {
        "id": "relacoes",
        "texto": "Suas relações com amigos e família têm sido afetadas negativamente pelos cuidados?",
        "peso": 1.0,
    },
    {
        "id": "exaustao",
        "texto": "Você se sente emocionalmente exausto por causa dos cuidados?",
        "peso": 2.0,  # peso maior: exaustão emocional é sinal crítico
    },
    {
        "id": "futuro",
        "texto": "Você sente que o futuro é incerto por causa da situação de cuidado?",
        "peso": 1.0,
    },
    {
        "id": "culpa",
        "texto": "Você se sente culpado quando não consegue fazer mais pelo seu familiar?",
        "peso": 1.0,
    },
    {
        "id": "ajuda",
        "texto": "Você sente que não recebe ajuda suficiente de outras pessoas para cuidar?",
        "peso": 0.5,
    },
]

# Escala de resposta para cada pergunta
ESCALA_RESPOSTA = {
    0: "Nunca",
    1: "Raramente",
    2: "Às vezes",
    3: "Frequentemente",
    4: "Sempre",
}

# Faixas de classificação baseadas na pontuação ponderada
# Cada faixa tem: limite máximo, nível, cor (para exibição), recomendação
FAIXAS = [
    {
        "limite":        15.0,
        "nivel":         "Baixo",
        "emoji":         "🟢",
        "descricao":     "Sobrecarga leve ou ausente",
        "recomendacao":  "Continue cuidando do seu bem-estar. Busque apoio preventivo.",
    },
    {
        "limite":        30.0,
        "nivel":         "Moderado",
        "emoji":         "🟡",
        "descricao":     "Sobrecarga moderada",
        "recomendacao":  "Considere buscar apoio psicológico e dividir tarefas com familiares.",
    },
    {
        "limite":        45.0,
        "nivel":         "Alto",
        "emoji":         "🟠",
        "descricao":     "Sobrecarga elevada",
        "recomendacao":  "Procure suporte profissional. Cuidar de si é tão importante quanto cuidar do familiar.",
    },
    {
        "limite":        float("inf"),  # sem limite superior
        "nivel":         "Crítico",
        "emoji":         "🔴",
        "descricao":     "Sobrecarga crítica — risco de burnout",
        "recomendacao":  "Busque ajuda profissional imediatamente. Você precisa de suporte urgente.",
    },
]


# ─── Funções puras (as que serão testadas) ──────────────────────────────────

def calcular_pontuacao(respostas):
    """
    Calcula a pontuação ponderada do questionário.

    Parâmetros:
        respostas: dicionário {id_pergunta: valor_0_a_4}
                   Exemplo: {"estresse": 3, "exaustao": 4, ...}

    Retorna:
        float com a pontuação total ponderada

    Exemplos:
        >>> calcular_pontuacao({})
        0.0
        >>> calcular_pontuacao({"exaustao": 4})
        8.0   # peso 2.0 × valor 4 = 8.0
        >>> calcular_pontuacao({"estresse": 2, "exaustao": 2})
        7.0   # (1.5 × 2) + (2.0 × 2) = 3.0 + 4.0 = 7.0
    """
    if not respostas:
        return 0.0

    # Cria um mapa de id → peso para acesso rápido
    pesos = {p["id"]: p["peso"] for p in PERGUNTAS}
    # Isso é uma dict comprehension: cria dicionário a partir de lista

    total = 0.0
    for id_pergunta, valor in respostas.items():
        peso = pesos.get(id_pergunta, 1.0)  # peso padrão 1.0 se não encontrar
        total += valor * peso

    return round(total, 2)


def classificar_pontuacao(pontuacao):
    """
    Classifica a pontuação em uma faixa de sobrecarga.

    Parâmetros:
        pontuacao: float com a pontuação calculada

    Retorna:
        dicionário da faixa correspondente (nivel, emoji, descricao, recomendacao)

    Exemplos:
        >>> classificar_pontuacao(0)["nivel"]
        'Baixo'
        >>> classificar_pontuacao(10)["nivel"]
        'Baixo'
        >>> classificar_pontuacao(20)["nivel"]
        'Moderado'
        >>> classificar_pontuacao(35)["nivel"]
        'Alto'
        >>> classificar_pontuacao(50)["nivel"]
        'Crítico'
    """
    for faixa in FAIXAS:
        if pontuacao <= faixa["limite"]:
            return faixa

    # Fallback: retorna a última faixa (crítico)
    # Nunca deve chegar aqui por causa do float("inf"), mas é boa prática
    return FAIXAS[-1]


def pontuacao_maxima_possivel():
    """
    Calcula qual seria a pontuação se todas as respostas fossem 4 (Sempre).

    Útil para calcular percentual relativo.

    Retorna:
        float com a pontuação máxima teórica
    """
    return sum(p["peso"] * 4 for p in PERGUNTAS)
    # Expressão geradora: para cada pergunta, calcula peso × 4 e soma tudo


def calcular_percentual(pontuacao):
    """
    Converte pontuação absoluta em percentual do máximo possível.

    Parâmetros:
        pontuacao: float

    Retorna:
        float de 0.0 a 100.0

    Exemplos:
        >>> calcular_percentual(0)
        0.0
        >>> calcular_percentual(pontuacao_maxima_possivel())
        100.0
    """
    maximo = pontuacao_maxima_possivel()
    if maximo == 0:
        return 0.0
    return round((pontuacao / maximo) * 100, 1)


def identificar_alertas_criticos(respostas):
    """
    Identifica perguntas específicas com resposta alta (≥ 3).
    Perguntas de alto peso com resposta alta merecem atenção especial.

    Parâmetros:
        respostas: dicionário {id_pergunta: valor}

    Retorna:
        lista de dicionários com as perguntas críticas
    """
    alertas = []

    for pergunta in PERGUNTAS:
        id_p = pergunta["id"]
        valor = respostas.get(id_p, 0)

        # Alerta se: resposta >= 3 E peso >= 1.5 (pergunta importante)
        if valor >= 3 and pergunta["peso"] >= 1.5:
            alertas.append({
                "pergunta": pergunta["texto"],
                "valor": valor,
                "descricao_valor": ESCALA_RESPOSTA[valor],
                "peso": pergunta["peso"],
            })

    # Ordena por peso decrescente (mais crítico primeiro)
    alertas.sort(key=lambda x: x["peso"], reverse=True)

    return alertas


def respostas_validas(respostas):
    """
    Valida se um dicionário de respostas é válido.

    Critérios:
    - Deve ser um dicionário
    - Todos os valores devem ser inteiros entre 0 e 4
    - Todas as chaves devem ser ids de perguntas válidos

    Parâmetros:
        respostas: qualquer valor para validar

    Retorna:
        True se válido, False caso contrário

    Exemplos:
        >>> respostas_validas({"estresse": 2})
        True
        >>> respostas_validas({"estresse": 5})   # valor fora do range
        False
        >>> respostas_validas({"inexistente": 2}) # id inválido
        False
        >>> respostas_validas(None)
        False
    """
    if not isinstance(respostas, dict):
        return False

    ids_validos = {p["id"] for p in PERGUNTAS}
    # set comprehension: cria conjunto (set) de ids válidos

    for id_p, valor in respostas.items():
        if id_p not in ids_validos:
            return False
        if not isinstance(valor, int):
            return False
        if valor < 0 or valor > 4:
            return False

    return True
