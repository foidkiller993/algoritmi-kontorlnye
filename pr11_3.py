# ПР 11, задача 3: обычный Ним и Misere Nim для (7, 7, 7) и тестовых наборов

def get_xor(piles):
    x = 0
    for p in piles:
        x ^= p
    return x


def misere_nim_winner(piles):
    # Отбрасываем пустые кучки, если они есть
    active = [p for p in piles if p > 0]
    if not active:
        return "Первый"
    # Если остались только единицы — смотрим чётность количества кучек
    if max(active) == 1:
        return "Первый" if len(active) % 2 == 0 else "Второй"
    # Пока есть кучка больше 1, победитель определяется обычным XOR
    return "Первый" if get_xor(active) != 0 else "Второй"


p = [7, 7, 7]
x = get_xor(p)
print(f"Позиция {p}: XOR = {x}")
print("Обычный Ним (Normal play): выигрывает Первый игрок.")
print("Выигрышный ход: забрать целиком любую кучку (7 камней), например -> [0, 7, 7], XOR = 0.")
print(f"Misere Nim для {p}: выигрывает {misere_nim_winner(p)} игрок (есть кучки > 1 и XOR != 0).\n")

tests = [(1, 1, 1), (1, 1), (2, 2), (3, 4, 5), (1, 2, 3)]
print("Проверка misere_nim_winner на пяти позициях:")
for pos in tests:
    print(f"  {str(pos):10s} -> XOR = {get_xor(pos)} -> побеждает: {misere_nim_winner(pos)}")
