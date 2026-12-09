# ПР 13, задача 2: доминирующие стратегии, упрощение матрицы и Парето-оптимальность

mat = [
    [(3, 3), (0, 5)],
    [(5, 0), (1, 1)]
]
names = ["L", "R"]

# Проверяем, какая стратегия строго доминирует у A и у B
dom_a = "R" if all(mat[1][j][0] > mat[0][j][0] for j in range(2)) else "нет"
dom_b = "R" if all(mat[i][1][1] > mat[i][0][1] for i in range(2)) else "нет"
print(f"Доминирующая стратегия игрока A: {dom_a}")
print(f"Доминирующая стратегия игрока B: {dom_b}")

# После удаления L у обоих игроков остается одна клетка (R, R)
print(f"После удаления доминируемых стратегий остаётся клетка: (R, R) = {mat[1][1]}")

# Поиск чистых NE в исходной игре
ne = []
for i in range(2):
    for j in range(2):
        if mat[i][j][0] == max(mat[k][j][0] for k in range(2)) and \
           mat[i][j][1] == max(mat[i][k][1] for k in range(2)):
            ne.append((names[i], names[j], mat[i][j]))
print("Равновесия Нэша в исходной игре:", ne)

# Проверка Парето-оптимальности
print("\nПроверка Парето-оптимальности всех профилей:")
for i in range(2):
    for j in range(2):
        u1, u2 = mat[i][j]
        better = []
        for r in range(2):
            for c in range(2):
                v1, v2 = mat[r][c]
                if v1 >= u1 and v2 >= u2 and (v1 > u1 or v2 > u2):
                    better.append((names[r], names[c], (v1, v2)))
        if not better:
            print(f"  ({names[i]}, {names[j]}) = {(u1, u2)} -> Парето-оптимален")
        else:
            print(f"  ({names[i]}, {names[j]}) = {(u1, u2)} -> НЕ Парето-оптимален, лучше для обоих: {better}")
