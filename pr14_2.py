# ПР 14, задача 2: задача торга (решение Нэша) и график переговорного множества
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def nash_bargaining(M, d):
    d1, d2 = d
    u1 = (M + d1 - d2) / 2
    u2 = (M - d1 + d2) / 2
    return u1, u2


M = 8
for d in [(1, 1), (2, 2), (3, 1)]:
    u1, u2 = nash_bargaining(M, d)
    prod = (u1 - d[0]) * (u2 - d[1])
    print(f"d = {d} -> решение Нэша u* = ({u1:.1f}, {u2:.1f}), "
          f"сумма = {u1 + u2:.1f}, произведение излишков = {prod:.1f}")

# Рисуем график в спокойной фиолетово-коралловой палитре
fig, ax = plt.subplots(figsize=(6.8, 5.2), dpi=150)

# Переговорное множество
ax.fill([0, M, 0], [0, 0, M], color='#EDE7F6', alpha=0.85, label='Переговорное множество (u1 + u2 <= 8)')
ax.plot([0, M, 0, 0], [0, 0, M, 0], color='#4A4A4A', lw=1.4)

# Граница Парето для d=(1,1)
ax.plot([1, 7], [7, 1], color='#5E35B1', lw=3.0, label='Граница Парето')

# Гипербола (u1-1)(u2-1)=9
xs = np.linspace(1.7, 7.6, 250)
ys = 1 + 9 / (xs - 1)
ok = ys <= 8.4
ax.plot(xs[ok], ys[ok], ':', color='#00897B', lw=1.8, label='(u1 - 1)(u2 - 1) = 9')

# Основные точки
ax.scatter([1], [1], color='#C62828', s=95, zorder=5, label='Точка разногласия d = (1, 1)')
ax.scatter([4], [4], color='#00897B', s=120, marker='D', zorder=6, label='Решение Нэша u* = (4, 4)')
ax.text(1.2, 0.75, 'd(1,1)', color='#C62828', fontsize=9.5, fontweight='bold')
ax.text(4.2, 4.2, 'u*(4,4)', color='#00695C', fontsize=9.5, fontweight='bold')

# Несимметричный вариант d=(3,1) -> u*=(5,3)
ax.scatter([3], [1], color='#EF6C00', s=70, zorder=5, label='Доп. случай: d=(3,1) -> u*=(5,3)')
ax.scatter([5], [3], color='#EF6C00', s=95, marker='D', zorder=6)
ax.plot([3, 5], [1, 3], '--', color='#EF6C00', lw=1.1)
ax.text(3.15, 0.7, '(3,1)', color='#E65100', fontsize=9)
ax.text(5.2, 3.15, '(5,3)', color='#E65100', fontsize=9)

ax.set_xlim(-0.3, 8.5)
ax.set_ylim(-0.3, 8.5)
ax.set_xlabel('Выигрыш 1-го игрока (u1)')
ax.set_ylabel('Выигрыш 2-го игрока (u2)')
ax.set_title('Задача торга (M = 8): граница Парето и решение Нэша')
ax.grid(True, linestyle=':', alpha=0.55)
ax.legend(loc='upper right', fontsize=8.3)
plt.tight_layout()

out_img = Path(__file__).resolve().parent.parent / 'images' / 'pr14_2_plot.png'
out_img.parent.mkdir(exist_ok=True)
plt.savefig(out_img)
plt.close()
print("График сохранён:", out_img.name)
