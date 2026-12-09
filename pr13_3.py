# ПР 13, задача 3: игра 3x3 — чистые NE, проверка доминирования и смешанные равновесия
import numpy as np


def find_pure_ne(m):
    res = []
    for i in range(len(m)):
        for j in range(len(m[0])):
            if m[i][j][0] == max(m[k][j][0] for k in range(len(m))) and \
               m[i][j][1] == max(m[i][k][1] for k in range(len(m[0]))):
                res.append((i, j))
    return res


def find_mixed_ne_2x2(A):
    # Для симметричной подматрицы 2x2
    a, b = A[0]
    c, d = A[1]
    denom = (b - d) + (c - a)
    if denom == 0:
        return None
    q = (b - d) / denom
    p = q  # так как подматрица симметрична (B = A^T)
    if 0 < p < 1 and 0 < q < 1:
        return (p, 1 - p), (q, 1 - q)
    return None


rows = ["Top", "Middle", "Bottom"]
cols = ["Left", "Center", "Right"]
mat = [
    [(5, 5), (0, 3), (4, 2)],
    [(3, 0), (4, 4), (1, 5)],
    [(2, 4), (5, 1), (3, 3)]
]

# 1. Чистые NE
pure = find_pure_ne(mat)
print("Чистые NE (3x3):", [(rows[i], cols[j], mat[i][j]) for i, j in pure])

# 2. Проверка строго доминируемых стратегий
dom_a = [rows[j] for j in range(3) for i in range(3)
         if i != j and all(mat[i][c][0] > mat[j][c][0] for c in range(3))]
dom_b = [cols[j] for j in range(3) for i in range(3)
         if i != j and all(mat[r][i][1] > mat[r][j][1] for r in range(3))]
print("Строго доминируемые стратегии A:", dom_a if dom_a else "нет")
print("Строго доминируемые стратегии B:", dom_b if dom_b else "нет")

# 3. Смешанное NE на подматрице 2x2 {Top, Middle} x {Left, Center}
sub_A = [[5, 0], [3, 4]]
p_sub, q_sub = find_mixed_ne_2x2(sub_A)
u_mix = 5 * q_sub[0] + 0 * q_sub[1]
u_bottom = 2 * q_sub[0] + 5 * q_sub[1]
print(f"\nСмешанное NE на подматрице 2x2 (Top/Middle x Left/Center):")
print(f"  p = ({p_sub[0]:.4f}, {p_sub[1]:.4f}, 0), q = ({q_sub[0]:.4f}, {q_sub[1]:.4f}, 0)")
print(f"  Ожидаемый выигрыш каждого: {u_mix:.4f} (10/3)")
print(f"  Выигрыш при отклонении в Bottom/Right: {u_bottom:.4f} < {u_mix:.4f} -> отклоняться невыгодно!")

# 4. Дополнительно: полностью смешанное NE 3x3
A_np = np.array([[x[0] for x in row] for row in mat], dtype=float)
M = np.vstack([A_np[0] - A_np[2], A_np[1] - A_np[2], [1, 1, 1]])
q3 = np.linalg.solve(M, [0, 0, 1])
u3 = float(A_np[0] @ q3)
print(f"\nПолностью смешанное NE 3x3: p = q = ({q3[0]:.2f}, {q3[1]:.2f}, {q3[2]:.2f}), выигрыш = {u3:.2f}")
