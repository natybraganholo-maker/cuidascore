# 🧠 CuidaScore

Calculadora de risco de burnout para cuidadores de idosos — com testes automatizados.

## O problema

Burnout de cuidador é invisível até virar crise. O cuidador vai adiando cuidar de si mesmo até não aguentar mais. O CuidaScore aplica uma versão simplificada da Escala Zarit — instrumento clínico validado internacionalmente — para medir a sobrecarga e recomendar ações antes que seja tarde.

## O que o app faz

- Questionário de 10 perguntas com pontuação ponderada (perguntas críticas valem mais)
- Classificação em 4 faixas: Baixo, Moderado, Alto, Crítico
- Alertas específicos para respostas preocupantes
- Histórico de avaliações para acompanhar evolução
- **30 testes automatizados com pytest**

## Como rodar

```bash
git clone https://github.com/natybraganholo-maker/cuidascore.git
cd cuidascore
python main.py
```

## Como rodar os testes

```bash
pytest
```

Saída esperada:
```
testes/test_pontuacao.py::TestCalcularPontuacao::test_dicionario_vazio_retorna_zero PASSED
testes/test_pontuacao.py::TestCalcularPontuacao::test_uma_resposta_sem_peso_especial PASSED
...
30 passed in 0.XXs
```

## Estrutura do projeto

```
cuidascore/
├── main.py              # Interface e menus
├── pontuacao.py         # Lógica pura (funções testáveis)
├── historico.py         # Persistência em JSON
├── pytest.ini           # Configuração do pytest
├── testes/
│   ├── __init__.py
│   └── test_pontuacao.py   # 30 testes automatizados
├── dados/
│   └── historico.json      # Gerado automaticamente
└── README.md
```

## Por que testes automatizados?

| Sem testes | Com testes |
|---|---|
| Você muda o código e torce para não quebrar | Você muda o código e roda `pytest` |
| Bug vai para produção | Bug é detectado imediatamente |
| "Funciona na minha máquina" | Funciona provadamente em qualquer máquina |
| Recrutador assume que você não sabe testar | Recrutador vê maturidade técnica real |

## Conceitos praticados

| Conceito | Onde aparece |
|---|---|
| Funções puras (sem efeitos colaterais) | Todo `pontuacao.py` |
| `pytest` e estrutura AAA | `testes/test_pontuacao.py` |
| `assert` com mensagens claras | Todos os testes |
| Classes de teste para organização | `TestCalcularPontuacao`, `TestClassificar...` |
| Testes de integração | `TestIntegracao` |
| Testes de casos extremos (edge cases) | `None`, listas, valores fora do range |
| `pytest.ini` para configuração | Raiz do projeto |
| Dict/set comprehension | `pontuacao.py` |
| `float("inf")` | Faixa crítica sem limite superior |

---

Quarto projeto de uma série focada em soluções para cuidadores de idosos.
