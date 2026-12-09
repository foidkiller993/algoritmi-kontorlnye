# ПР 11, задача 2: позиция (2, 3, 4, 5), проверка всех ходов и симуляция партии

def calc_xor(arr):
    res = 0
    for val in arr:
        res ^= val
    return res


def make_step(arr):
    # Если XOR != 0, сводим его к 0; если XOR == 0, просто берем 1 камень из первой непустой кучки
    x = calc_xor(arr)
    if x != 0:
        for i, val in enumerate(arr):
            if (val ^ x) < val:
                return i, val - (val ^ x)
    for i, val in enumerate(arr):
        if val > 0:
            return i, 1
    return None


start = [2, 3, 4, 5]
print("Начальная позиция:", start, "| XOR =", calc_xor(start))
print("Так как XOR = 0, позиция проигрышная для 1-го игрока.\n")

# Перебираем все возможные первые ходы первого игрока
bad_found = False
cnt = 0
print("Проверка всех ходов 1-го игрока:")
for i, val in enumerate(start):
    for take in range(1, val + 1):
        cnt += 1
        nxt = start[:]
        nxt[i] -= take
        x_nxt = calc_xor(nxt)
        if x_nxt == 0:
            bad_found = True
        print(f"  {cnt:2d}) -{take} из кучки {i + 1} -> {nxt}, XOR = {x_nxt} (выигрышно для 2-го)")

print(f"Всего проверено ходов: {cnt}. Все дают XOR != 0: {'Да' if not bad_found else 'Нет'}\n")

# Симуляция компьютер против компьютера
cur = start[:]
player = 1
move_no = 0
print("Ход симуляции:")
while sum(cur) > 0:
    move_no += 1
    i, take = make_step(cur)
    cur[i] -= take
    print(f"  Ход {move_no:2d} (Игрок {player}): взял {take} из кучки {i + 1} -> {cur} (XOR={calc_xor(cur)})")
    if sum(cur) == 0:
        print(f"Победитель симуляции: Игрок {player}!")
        break
    player = 2 if player == 1 else 1
