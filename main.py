import heapq
import math
from collections import Counter


class HuffmanNode:
    """Вузол дерева Хаффмана."""
    def __init__(self, char, freq, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    # Порівняння вузлів за частотою для роботи черги з пріоритетом (heapq)
    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(text):
    """Будує дерево Хаффмана на основі частоти символів у тексті."""
    frequencies = Counter(text)
    priority_queue = [HuffmanNode(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(priority_queue)

    # Особливий випадок, якщо рядок складається лише з одного унікального символу
    if len(priority_queue) == 1:
        only_node = heapq.heappop(priority_queue)
        return HuffmanNode(None, only_node.freq, left=only_node)

    # Поки в списку більше одного вузла, об'єднуємо два вузли з найменшою вагою
    while len(priority_queue) > 1:
        left_child = heapq.heappop(priority_queue)
        right_child = heapq.heappop(priority_queue)
        merged = HuffmanNode(
            char=None,
            freq=left_child.freq + right_child.freq,
            left=left_child,
            right=right_child
        )
        heapq.heappush(priority_queue, merged)

    return priority_queue[0]


def generate_codes(node, current_code="", codes=None):
    """Рекурсивно обходить дерево та формує словник кодів (0 — ліворуч, 1 — праворуч)."""
    if codes is None:
        codes = {}
    if node is None:
        return codes

    if node.char is not None:
        codes[node.char] = current_code or "0"
        return codes

    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)
    return codes


def encode_text(text, codes):
    """Кодує текст за словником Хаффмана."""
    return "".join(codes[char] for char in text)


def decode_text(encoded_bits, root):
    """Декодує бітовий рядок назад у текст за деревом Хаффмана."""
    decoded_chars = []
    current_node = root
    for bit in encoded_bits:
        current_node = current_node.left if bit == "0" else current_node.right
        if current_node.char is not None:
            decoded_chars.append(current_node.char)
            current_node = root
    return "".join(decoded_chars)


def analyze_phrase(phrase):
    if not phrase:
        print("Помилка: рядок порожній.")
        return

    root = build_huffman_tree(phrase)
    codes = generate_codes(root)
    encoded = encode_text(phrase, codes)
    decoded = decode_text(encoded, root)

    # Розрахунок довжин
    huffman_bits = len(encoded)
    unique_chars = len(codes)
    # Кількість бітів на 1 символ при рівномірному кодуванні: ceil(log2(N))
    bits_per_char_uniform = max(1, math.ceil(math.log2(unique_chars)))
    uniform_bits = len(phrase) * bits_per_char_uniform

    print(f"Вихідна фраза: '{phrase}' (довжина: {len(phrase)} символів)")
    print("\nТаблиця кодів Хаффмана:")
    for char, code in sorted(codes.items(), key=lambda x: (len(x[1]), x[0])):
        print(f"  '{char}' -> {code}")

    print(f"\nЗакодований рядок: {encoded}")
    print(f"Перевірка декодування: '{decoded}'")
    print("-" * 55)
    print(f"Довжина за кодом Хаффмана: {huffman_bits} біт")
    print(f"Довжина рівномірним кодом ({bits_per_char_uniform} біт/символ): {uniform_bits} біт")
    print(f"Економія: {uniform_bits - huffman_bits} біт ({(1 - huffman_bits / uniform_bits) * 100:.1f}%)")


if __name__ == "__main__":
    # Перевірка на прикладі з лекції та довільній фразі
    analyze_phrase("абабагаламага")