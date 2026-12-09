# ПР 12, задача 2: альфа-бета-отсечение и сравнение с минимаксом

tree = [
    [4, 8, 6],  # MIN 1
    [2, 9, 5],  # MIN 2
    [7, 3, 8],  # MIN 3
]

# Обычный минимакс (смотрит все листья)
mm_seen = 0
mm_best = -float('inf')
for sub in tree:
    cur_min = float('inf')
    for x in sub:
        mm_seen += 1
        if x < cur_min:
            cur_min = x
    if cur_min > mm_best:
        mm_best = cur_min

# Альфа-бета слева направо с выводом отсечений
alpha = -float('inf')
ab_seen = 0
cut_list = []

print("Трассировка альфа-бета (старт: alpha = -inf, beta = +inf):")
for idx, sub in enumerate(tree, 1):
    beta = float('inf')
    print(f"  Узел MIN {idx} {sub}, пришло alpha = {alpha}:")
    for k, leaf in enumerate(sub):
        ab_seen += 1
        beta = min(beta, leaf)
        print(f"    смотрим лист {leaf} -> beta = {beta}")
        if alpha >= beta:
            dropped = sub[k + 1:]
            if dropped:
                cut_list.extend(dropped)
                print(f"    отсечение (alpha={alpha} >= beta={beta})! Пропущены листья: {dropped}")
            break
    alpha = max(alpha, beta)
    print(f"  После MIN {idx}: в корне MAX теперь alpha = {alpha}")

total = sum(len(b) for b in tree)
print("\nСравнение:")
print(f"  Минимакс:     корень = {mm_best}, просмотрено листьев = {mm_seen} из {total}")
print(f"  Альфа-бета:   корень = {alpha}, просмотрено листьев = {ab_seen} из {total}")
print(f"  Отсечено листьев: {len(cut_list)} ({cut_list}), экономия = {len(cut_list) / total * 100:.1f}%")
