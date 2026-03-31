# Laboratório P2-01: Algoritmo BPE e WordPiece

## Objetivo
Construir o motor básico do algoritmo BPE (Byte Pair Encoding) do zero e explorar o funcionamento do WordPiece na prática através da biblioteca Hugging Face.

## Estrutura do Projeto

### Tarefa 1: O Motor de Frequências
Implementação da função `get_stats(vocab)` que identifica todos os pares adjacentes de caracteres/símbolos no corpus e retorna suas frequências.

**Validação**: O par `('e', 's')` retorna frequência 9 conforme esperado.

### Tarefa 2: O Loop de Fusão
Implementação da função `merge_vocab(pair, v_in)` que realiza a fusão dos pares mais frequentes. O treinamento executa 5 iterações, onde em cada uma:
- Identifica o par mais frequente
- Realiza a fusão
- Exibe o estado do vocabulário

Resultado: Formação de tokens morfológicos como `est</w>` (sufixo superlativo).

### Tarefa 3: Integração Industrial e WordPiece

#### O Algoritmo WordPiece
O WordPiece é um algoritmo de segmentação de sub-palavras utilizado em modelos como BERT. Diferentemente do BPE clássico que usa frequência, o WordPiece utiliza uma abordagem probabilística baseada na verossimilhança.

#### Os Sinais ## no WordPiece
O símbolo `##` prefixado em um token (ex: `##mente`, `##ção`) indica que esse token é uma continuação de uma palavra que começou em um token anterior. Não é o início de uma nova palavra independente.

**Exemplo**: A palavra "inconstitucionalmente" pode ser tokenizada como:
- `in`
- `##cons`
- `##titu`
- `##cio`
- `##nal`
- `##mente`

#### Por que Sub-palavras Evitam o Travamento do Modelo
1. **Cobertura Léxica**: Ao dividir palavras raras ou desconhecidas em sub-unidades menores, o modelo consegue representar praticamente qualquer palavra usando uma combinação de sub-palavras comuns.

2. **Vocabulário Otimizado**: Em vez de manter um vocabulário de milhões de palavras (impossível de treinar eficientemente), o WordPiece mantém um vocabulário controlado (tipicamente 20.000 a 30.000 tokens) que consegue representar a maioria dos idiomas.

3. **Generalização Morfológica**: O modelo aprende padrões morfológicos comuns. Sufixos como `-mente`, `-ção`, `-ismo` são aprendidos uma única vez e reutilizados em múltiplas palavras.

4. **Palavras Desconhecidas**: Quando encontra uma palavra que nunca viu, o modelo consegue segmentá-la em sub-palavras conhecidas, ao invés de substituir por um token especial `[UNK]`.

Essa estratégia é fundamental para modelos multilíngues como BERT, que precisam lidar com vocabulários muito maiores e maior variabilidade linguística.

## Instruções de Uso

### 1. Criar e Ativar Ambiente Virtual
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 3. Executar o Script
```bash
python bpe_tokenizer.py
```

## Saída Esperada
O script exibe:
- Frequências de pares de símbolos da Tarefa 1
- Validação do par `('e', 's')` com frequência 9
- 5 iterações de fusão com tokens evolução
- Tokens WordPiece da frase em português

---

Partes geradas/complementadas com IA (Claude - Anthropic), revisadas por João Filho
