from collections import defaultdict, Counter
from transformers import AutoTokenizer


def get_stats(vocab):
    pairs = defaultdict(int)
    for word, freq in vocab.items():
        symbols = word.split()
        for i in range(len(symbols) - 1):
            pair = (symbols[i], symbols[i + 1])
            pairs[pair] += freq
    return pairs


def merge_vocab(pair, v_in):
    v_out = {}
    bigram = ' '.join(pair)
    replacement = ''.join(pair)
    for word in v_in:
        new_word = word.replace(bigram, replacement)
        v_out[new_word] = v_in[word]
    return v_out


def main():
    vocab = {
        'l o w </w>': 5,
        'l o w e r </w>': 2,
        'n e w e s t </w>': 6,
        'w i d e s t </w>': 3
    }

    print("=" * 60)
    print("TAREFA 1: O MOTOR DE FREQUÊNCIAS")
    print("=" * 60)
    print("\nVocabulário inicial:")
    for word, freq in vocab.items():
        print(f"  {word}: {freq}")

    pairs = get_stats(vocab)
    max_pair = max(pairs, key=pairs.get)
    max_freq = pairs[max_pair]

    print(f"\nPares mais frequentes:")
    sorted_pairs = sorted(pairs.items(), key=lambda x: x[1], reverse=True)[:10]
    for pair, freq in sorted_pairs:
        print(f"  {pair}: {freq}")

    print(f"\nPar ('e', 's') tem frequência: {pairs[('e', 's')]}")
    print(f"Validação: A frequência deve ser 9 (6 em 'newest' + 3 em 'widest')")

    print("\n" + "=" * 60)
    print("TAREFA 2: O LOOP DE FUSÃO")
    print("=" * 60)

    num_iterations = 5
    for iteration in range(1, num_iterations + 1):
        pairs = get_stats(vocab)
        best = max(pairs, key=pairs.get)
        print(f"\nIteração {iteration}:")
        print(f"  Par mais frequente: {best} com frequência {pairs[best]}")
        vocab = merge_vocab(best, vocab)
        print(f"  Vocabulário após fusão:")
        for word, freq in sorted(vocab.items()):
            print(f"    {word}: {freq}")

    print("\n" + "=" * 60)
    print("TAREFA 3: INTEGRAÇÃO INDUSTRIAL E WORDPIECE")
    print("=" * 60)

    tokenizer = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")
    
    text = "Os hiper-parâmetros do transformer são inconstitucionalmente difíceis de ajustar."
    tokens = tokenizer.tokenize(text)
    
    print(f"\nTexto original:")
    print(f"  {text}")
    print(f"\nTokens WordPiece:")
    for i, token in enumerate(tokens, 1):
        print(f"  {i}. {token}")


if __name__ == "__main__":
    main()
