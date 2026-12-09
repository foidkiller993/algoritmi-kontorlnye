# ПР 14, задача 3: значение Шепли (через перестановки), проверка ядра и диаграмма
from itertools import permutations
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def shapley_value(players, v):
    # Считаем средний маргинальный вклад по всем n! перестановкам игроков
    totals = {p: 0.0 for p in players}
    perms = list(permutations(players))
    for order in perms:
        cur = set()
        for p in order:
            before = v[frozenset(cur)]
            cur.add(p)
            after = v[frozenset(cur)]
            totals[p] += (after - before)
    return {p: totals[p] / len(perms) for p in players}


players = ['A', 'B', 'C', 'D']
v = {
    frozenset(): 0,
    frozenset(['A']): 5, frozenset(['B']): 3, frozenset(['C']): 2, frozenset(['D']): 1,
    frozenset(['A', 'B']): 10, frozenset(['A', 'C']): 9, frozenset(['A', 'D']): 8,
    frozenset(['B', 'C']): 6, frozenset(['B', 'D']): 5, frozenset(['C', 'D']): 4,
    frozenset(['A', 'B', 'C']): 14, frozenset(['A', 'B', 'D']): 13,
    frozenset(['A', 'C', 'D']): 12, frozenset(['B', 'C', 'D']): 11,
    frozenset(['A', 'B', 'C', 'D']): 20,
}

phi = shapley_value(players, v)
print("Значения Шепли:")
for p in players:
    print(f"  Игрок {p}: {phi[p]:.2f}")
print(f"Сумма долей: {sum(phi.values()):.2f} (v(N) = {v[frozenset(players)]})")

# Проверка ядра для всех 15 непустых коалиций
bad = []
print("\nПроверка условий ядра (сумма phi >= v(S)):")
for S, val in v.items():
    if not S:
        continue
    s_phi = sum(phi[p] for p in S)
    ok = s_phi >= val - 1e-9
    if not ok:
        bad.append(sorted(S))
    name = "{" + ",".join(sorted(S)) + "}"
    print(f"  {name:9s}: {s_phi:5.2f} >= {val:2d} -> {'да' if ok else 'нет'}")

print("\nЛежит ли распределение в ядре:", "Да (все 15 неравенств выполнены)" if not bad else f"Нет, нарушено для {bad}")

# Строим столбчатую диаграмму
fig, ax = plt.subplots(figsize=(6.4, 4.3), dpi=150)
vals = [phi[p] for p in players]
bar_colors = ['#5E35B1', '#3949AB', '#00897B', '#7CB342']
bars = ax.bar(players, vals, color=bar_colors, width=0.5, edgecolor='#333333')

for b, val in zip(bars, vals):
    pct = val / 20 * 100
    ax.text(b.get_x() + b.get_width() / 2, val + 0.25, f"{val:.2f}\n({pct:.1f}%)",
            ha='center', va='bottom', fontsize=9.5, fontweight='bold')

ax.set_ylim(0, 9.2)
ax.set_xlabel('Игроки')
ax.set_ylabel('Доля по Шепли')
ax.set_title('Распределение выигрыша v(N) = 20 по значению Шепли')
ax.grid(axis='y', linestyle=':', alpha=0.6)
plt.tight_layout()

out_img = Path(__file__).resolve().parent.parent / 'images' / 'pr14_3_plot.png'
out_img.parent.mkdir(exist_ok=True)
plt.savefig(out_img)
plt.close()
print("Диаграмма сохранена:", out_img.name)
