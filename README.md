# Atividade Prática 2 – Programação Avançada

A empresa do agronegócio AGRO-XYZ monitora mensalmente a produção de culturas
agrícolas como Trigo, Milho, Soja, etc. Essas culturas são acompanhadas em 50 fazendas
distribuídas por diferentes regiões do país, ao longo de 12 meses. Cada fazenda registra a
produção (em toneladas) de cada cultura mensalmente. Para facilitar a análise, esses dados
são organizados em uma única matriz de dimensões 50 × 12, com 50 linhas (fazendas) e 12
colunas (meses).

Você foi contratado para desenvolver um programa em Python para a AGRO-XYZ, cujo
foco é a manipulação de dados com NumPy, para a análise anual dos dados de culturas. Para
validar o seu programa, a empresa indicou que poderiam ser utilizados dados sintéticos (si-
mulando a coleta de um ano de dados de uma determinada cultura), gerados por um código
disponibilizado pelo setor de desenvolvimento da AGRO-XYZ. Para gerar a matriz que será uti-
lizada, você deverá utilizar a função definida abaixo (gerar_matriz_producao), que requisita
como parâmetro o número da sua matrícula.

```python
import numpy as np

def gerar_matriz_producao(matricula, fazendas=50, meses=12):
    np.random.seed(matricula)
    matriz = np.zeros((fazendas, meses))
    for fazenda in range(50):
        base = 80 + (matricula % 100) + fazenda * 2
        variacao = np.random.normal(0, 10, 12)
        matriz[fazenda, :] = np.maximum(base + variacao, 20)
    return matriz
```

## Requisitos do Sistema

O programa deve conter uma classe chamada `SistemaProducao`, contendo:
- um atributo privado para armazenar a matriz gerada;
- métodos que realizem as operações abaixo implementadas exclusivamente com NumPy.
    1. Cálculo da produção total anual de cada fazenda, que deverá retornar um array de 50 × 1.
    2. Cálculo da média de produção em cada mês, que deverá retornar um array de 12 × 1.
    3. Identificação da fazenda mais produtiva do ano, que deverá retornar um inteiro correspondente ao índice na matriz.
    4. Identificação do mês com maior produção total acumulada, que deverá retornar um inteiro correspondente ao índice na matriz.
    5. Normalização da matriz para o intervalo [0, 1], conforme o exercício apresentado em aula, dada por:
    $$
    norm = (x − min)/(max − min).
    $$
    6. Gerar uma nova matriz filtrada, contendo apenas as fazendas cuja produção anual esteja acima da média geral.
    7. Calcular a variação percentual da produção de cada fazenda do primeiro para o último mês, que deverá retornar um array de 50 × 1.
    8. Identificação da fazenda com menor variação de produção ao longo dos meses (calculada por meio do desvio padrão), que deverá retornar um inteiro correspondente ao índice na matriz e o valor de variação (retorno múltiplo).

Além disso, a sua solução deve ter um Programa Principal que teste cada um dos requisitos
estabelecidos acima, considerando como semente para a função de geração dos dados a sua
matrícula. Para complementar a análise gerada com seu programa, você deverá fornecer um
relatório (em formato PDF), onde deverá constar o resultado da chamada de cada método (um
print da tela). Além do resultado, você deverá apresentar uma descrição breve de como foi
implementado o método e como o Numpy foi utilizado.

## Regras e Observações

- Não serão aceitos códigos produzidos por ferramentas de IA.
- A organização, clareza e boas práticas serão avaliadas.
- Relatórios gerados por IA serão desconsiderados.

## Critérios de Avaliação

- Uso correto de NumPy: 40%
- Organização básica com POO: 15%
- Clareza do relatório: 30%
- Boas práticas e qualidade geral do código: 5%