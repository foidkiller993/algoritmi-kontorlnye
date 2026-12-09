# ПР 11, задача 1: анализ позиции (1, 3, 5) в игре Ним
from functools import reduce
import operator


def nim_sum(piles):
    return reduce(operator.xor, piles, 0)


def all_good_moves(piles):
    s = nim_sum(piles)
    if s == 0:
        return []
    ans = []
    for num, count in enumerate(piles):
        left = count ^ s
        if left < count:
            ans.append((num, count - left, left))
    return ans


piles = [1, 3, 5]
s = nim_sum(piles)

print("Позиция:", piles)
for i, c in enumerate(piles, 1):
    print(f"Кучка {i}: {c} -> {c:03b}")
print(f"Общий XOR: {s} ({s:03b})")

if s != 0:
    print("Итог: позиция выигрышная для 1-го игрока.")
else:
    print("Итог: позиция проигрышная для 1-го игрока.")

moves = all_good_moves(piles)
print("Найденные выигрышные ходы:", len(moves))
for idx, take, remain in moves:
    after = list(piles)
    after[idx] = remain
    print(f"  -> Из кучки {idx + 1} забрать {take} камня(ей), останется {after}, XOR = {nim_sum(after)}")

if moves:
    idx, take, _ = moves[0]
    print(f"Первый подходящий ход: кучка {idx + 1}, убрать {take}.")
