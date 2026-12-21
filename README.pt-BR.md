# Otimizador de Layout Fabril

![Python](https://img.shields.io/badge/Python-16324F?style=flat-square) ![SciPy](https://img.shields.io/badge/SciPy-096B66?style=flat-square) ![Matplotlib](https://img.shields.io/badge/Matplotlib-365B89?style=flat-square)

**Demonstração:** Protótipo Python de otimização de layout; gráficos gerados localmente.

[English](README.md) · [GitHub Actions](https://github.com/pedrodenadai29/factory-layout-optimization/actions)

Protótipo em Python que utiliza **Simulated Annealing** para testar posições de máquinas em uma área fabril e comparar o tempo estimado do fluxo antes e depois da otimização.

## Exemplo ilustrativo

A distância mais curta entre duas máquinas pode aumentar o percurso da linha inteira. Compare a sequência completa mantendo o mesmo tempo de processo.

| Situação | Como interpretar |
| --- | --- |
| Percurso de 32 m | Quatro operações de 5 min mais 32 min de transporte totalizam 52 min. |
| Percurso de 24 m | O total cai para 44 min. Os 8 min de diferença vêm do transporte. |

## Vale a pena aproximar duas máquinas?

1. Defina as dimensões da fábrica, as máquinas e a sequência de processamento no script. O cálculo soma os deslocamentos entre operações consecutivas.
2. Execute a busca e compare os dois desenhos. O algoritmo testa novas posições, penaliza conflitos geométricos e pode aceitar temporariamente uma piora para explorar outras configurações.
3. Como os tempos de processamento são fixos, a diferença de tempo vem do percurso. Confira corredores e obstáculos reais antes de propor uma mudança física.

## Fluxo de trabalho

```mermaid
flowchart TD
    A["Posições"] --> B["Distância"]
    A --> C["Penalidades"]
    B --> D["Custo"]
    C --> D
    D --> E["Busca"]
    E --> A
    E --> F["Comparação"]
```

**Para explorar o código** · [layout-inteligente.py](layout-inteligente.py)

## Modelo atual

A implementação versionada utiliza parâmetros definidos diretamente no início de `layout-inteligente.py`:

- Área fabril de referência: 50 m × 30 m.
- Quatro máquinas de exemplo, com posição e dimensões pré-configuradas.
- Distância mínima parametrizada: 2 m.
- Tempo fixo de processamento: 5 minutos por máquina.
- Tempo de deslocamento: 1 minuto por metro.

O script calcula a distância euclidiana da saída de uma máquina até a entrada da máquina seguinte na ordem em que estão declaradas, soma os tempos fixos de processamento e aplica penalidades para sobreposição/proximidade e posições fora dos limites da fábrica.

**Atenção:** os valores são exemplos editáveis no código. A versão atual não possui formulário de entrada nem importa um layout de CAD/Excel; para testar outro cenário, altere as dimensões, as máquinas e os parâmetros operacionais no próprio script.

## Método de otimização

O programa utiliza `scipy.optimize.dual_annealing`, uma implementação de recozimento simulado. A função de custo combina a distância do fluxo sequencial com penalidades geométricas.

O método é heurístico: pode encontrar configurações melhores para o cenário informado, mas não comprova um ótimo global. A qualidade do resultado depende dos dados, da função de custo, das restrições modeladas e dos parâmetros de execução.

## Execução

Requisitos:

- Python 3.8 ou superior.
- NumPy, Matplotlib e SciPy.

Instale as dependências:

~~~bash
python -m pip install -r requirements.txt
~~~

Execute na pasta do projeto:

~~~bash
python layout-inteligente.py
~~~

O programa imprime os tempos estimados antes e depois e exibe os dois gráficos. As imagens são salvas no diretório de trabalho como `layout-inicial.png` e `layout-otimizado.png`.

## Arquivos de referência

- [Script principal](layout-inteligente.py)
- [Layout inicial de exemplo](layout-inicial.png)
- [Layout otimizado de exemplo](layout-otimizado.png)

![Comparação dos layouts gerada pelo modelo atual](docs/demo-preview.jpg)

Comparação de layouts gerada pelo modelo atual; cenário ilustrativo com quatro máquinas e parâmetros de exemplo. Os resultados variam com a execução da heurística. Os arquivos gráficos anteriores permanecem como referência histórica.

## Limitações do cenário atual

- O fluxo é considerado na ordem fixa das máquinas declaradas no código; não existe matriz de fluxo entre todos os pares de máquinas.
- O tempo de processamento é igual para todas as máquinas no modelo atual.
- As restrições geométricas são tratadas por penalidades na função de custo; o resultado deve ser inspecionado visualmente.
- Não são modelados, nesta versão, demanda por produto, rotas alternativas, corredores, áreas de segurança, restrições de utilidades ou movimentação de empilhadeiras.

Use os resultados como apoio à análise preliminar. A validação de um layout industrial exige dados reais de fluxo, restrições físicas e avaliação de segurança.
