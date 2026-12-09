# ПР 13, задача 1: равновесия Нэша (чистые и смешанные) в игре 2x2

def find_pure_ne(payoffs):
    rows = len(payoffs)
    cols = len(payoffs[0])
    ans = []
    for r in range(rows):
        for c in range(cols):
            max_a = max(payoffs[k][c][0] for k in range(rows))
            max_b = max(payoffs[r][k][1] for k in range(cols))
            if payoffs[r][c][0] == max_a and payoffs[r][c][1] == max_b:
                ans.append((r, c))
    return ans


def find_mixed_ne_2x2(A, B):
    # Из безразличия A ищем q (вероятность B1)
    a, b = A[0]
    c, d = A[1]
    dq = (b - d) + (c - a)
    q = (b - d) / dq if dq != 0 else None

    # Из безразличия B ищем p (вероятность A1)
    b11, b12 = B[0]
    b21, b22 = B[1]
    dp = (b11 - b12) + (b22 - b21)
    p = (b22 - b21) / dp if dp != 0 else None

    if p is not None and q is not None and 0 < p < 1 and 0 < q < 1:
        return (p, 1 - p), (q, 1 - q)
    return None


# Матрица из задания 1
mat = [
    [(4, 3), (1, 4)],
    [(3, 1), (2, 2)]
]
r_lbl = ["A1", "A2"]
c_lbl = ["B1", "B2"]

print("Проверка клеток на лучшие ответы:")
for r in range(2):
    for c in range(2):
        ok_a = mat[r][c][0] >= max(mat[k][c][0] for k in range(2))
        ok_b = mat[r][c][1] >= max(mat[r][k][1] for k in range(2))
        print(f"  ({r_lbl[r]}, {c_lbl[c]}) = {mat[r][c]} | лучшее для A: {ok_a}, для B: {ok_b}")

pure = find_pure_ne(mat)
print("\nЧистые NE:", [(r_lbl[r], c_lbl[c], mat[r][c]) for r, c in pure])

# Проверка доминирования у B: B2 всегда лучше B1 (4 > 3 и 2 > 1)
if all(mat[r][1][1] > mat[r][0][1] for r in range(2)):
    print("Доминирующая стратегия: у игрока B стратегия B2 строго доминирует B1.")

A = [[cell[0] for cell in row] for row in mat]
B = [[cell[1] for cell in row] for row in mat]
mixed = find_mixed_ne_2x2(A, B)
if mixed is None:
    print("Смешанное NE: не существует (уравнение безразличия для B не имеет решения из-за доминирования B2).")
else:
    print("Смешанное NE:", mixed)
