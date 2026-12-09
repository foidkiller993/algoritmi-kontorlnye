# ПР 12, задача 3: минимакс для дерева крестиков-ноликов

def ttt_minimax(node, is_x):
    # Дерево задается словарем {'name': ..., 'val': ...} или {'name': ..., 'next': [...]}
    if 'val' in node:
        return node['val'], [node['name']]

    best_path = None
    best_score = -999 if is_x else 999
    for child in node['next']:
        score, sub_path = ttt_minimax(child, not is_x)
        if (is_x and score > best_score) or (not is_x and score < best_score):
            best_score = score
            best_path = [node['name']] + sub_path
    return best_score, best_path


# Дерево с рисунка: 1 = победа X, -1 = победа O, 0 = ничья
ttt_tree = {
    'name': 'X (старт)',
    'next': [
        {'name': 'O (ветка 1)', 'next': [{'name': 'лист +1', 'val': 1}, {'name': 'лист 0 (а)', 'val': 0}, {'name': 'лист 0 (б)', 'val': 0}]},
        {'name': 'O (ветка 2)', 'next': [{'name': 'лист -1', 'val': -1}, {'name': 'лист +1', 'val': 1}]},
        {'name': 'O (ветка 3)', 'next': [{'name': 'лист 0', 'val': 0}, {'name': 'лист -1', 'val': -1}]},
        {'name': 'O (ветка 4)', 'next': [{'name': 'лист 0', 'val': 0}, {'name': 'лист +1', 'val': 1}]},
    ]
}

print("Оценки веток после хода X (O выбирает минимум):")
good_moves = []
for branch in ttt_tree['next']:
    sc, pth = ttt_minimax(branch, is_x=False)
    print(f"  {branch['name']}: оценка = {sc}, ответ O -> {' -> '.join(pth)}")
    if sc == 0:
        good_moves.append(branch['name'])

root_score, best_seq = ttt_minimax(ttt_tree, is_x=True)
print(f"\nЗначение корня: {root_score} (ничья при оптимальной игре обоих)")
print("Оптимальные ходы для X:", ", ".join(good_moves))
print("Оптимальная цепочка ходов:", " -> ".join(best_seq))
