# ПР 12, задача 1: минимакс на дереве глубины 2

def run_minimax(tree, is_max=True):
    # Если дошли до числа (листа) — просто возвращаем его
    if isinstance(tree, (int, float)):
        return tree
    vals = [run_minimax(sub, not is_max) for sub in tree]
    return max(vals) if is_max else min(vals)


# Дерево из задания 1: корень MAX -> 3 узла MIN -> по 3 листа
game_tree = [
    [5, 7, 2],  # ветвь 1 (MIN 1)
    [9, 4, 6],  # ветвь 2 (MIN 2)
    [3, 8, 1],  # ветвь 3 (MIN 3)
]

min_vals = []
for i, branch in enumerate(game_tree, 1):
    v = run_minimax(branch, is_max=False)
    min_vals.append(v)
    print(f"MIN {i} (листья {branch}) -> значение = {v}")

root_val = run_minimax(game_tree, is_max=True)
best_idx = min_vals.index(root_val) + 1

print(f"\nКорень MAX = max({min_vals}) = {root_val}")
print(f"Оптимальный ход для MAX: поддерево MIN {best_idx} (лист {root_val})")
