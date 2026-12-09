# ПР 14, задача 1: анализ 4 типов аукционов, ставка игрока B и эквивалентность доходов
import random

vals = {'A': 120, 'B': 150, 'C': 90, 'D': 175}
ranked = sorted(vals.items(), key=lambda kv: kv[1], reverse=True)
top_name, top_val = ranked[0]
second_val = ranked[1][1]

print("Оценки участников (тыс. руб.):", vals)
print(f"1) Английский аукцион: победитель {top_name}, цена = {second_val}, излишек = {top_val - second_val}")

# Голландский аукцион от 200 вниз с шагом 25
price = 200
while price > top_val:
    price -= 25
print(f"2) Голландский (шаг 25, по оценке): победитель {top_name}, цена = {price}, излишек = {top_val - price}")
# Со стратегической ставкой b = 3/4 * v (n=4)
strat = {k: 0.75 * v for k, v in vals.items()}
price_s = 200
while price_s > strat[top_name]:
    price_s -= 25
print(f"   Голландский (шаг 25, стратег.):  победитель {top_name}, цена = {price_s}, излишек = {top_val - price_s}")

print(f"3) Закрытый первой цены (правдиво): победитель {top_name}, цена = {top_val}, излишек = 0")
print(f"   Закрытый первой цены (3/4 * v):  победитель {top_name}, цена = {strat[top_name]:.2f}, излишек = {top_val - strat[top_name]:.2f}")
print(f"4) Аукцион Викри (второй цены):     победитель {top_name}, цена = {second_val}, излишек = {top_val - second_val}")

# Проверка поведения игрока B (истинная оценка 150) в аукционе Викри
print("\nИгрок B (оценка 150) в аукционе Викри:")
for bid_b in [150, 200]:
    bids = dict(vals)
    bids['B'] = bid_b
    order = sorted(bids.items(), key=lambda kv: kv[1], reverse=True)
    win, pay = order[0][0], order[1][1]
    surplus_b = (vals['B'] - pay) if win == 'B' else 0
    print(f"  Если B ставит {bid_b}: победил {win}, цена {pay}, излишек B = {surplus_b}")

# Теорема об эквивалентности доходов (n=4, оценки равномерно на [0, 200])
n = 4
V = 200
theo = (n - 1) / (n + 1) * V
random.seed(15)
runs = 50000
s_vickrey = 0.0
s_first = 0.0
for _ in range(runs):
    sample = sorted([random.uniform(0, V) for _ in range(n)], reverse=True)
    s_vickrey += sample[1]
    s_first += ((n - 1) / n) * sample[0]

print(f"\nПроверка эквивалентности доходов (U[0, {V}], n={n}, {runs} симуляций):")
print(f"  Теоретический ожидаемый доход продавца: {theo:.2f} тыс. руб.")
print(f"  Средний доход (Английский / Викри):     {s_vickrey / runs:.2f} тыс. руб.")
print(f"  Средний доход (Закр. 1-й / Голландск.): {s_first / runs:.2f} тыс. руб.")
