K = int(input().strip())

# Читаем текст
text = ""
while True:
    line = input().strip()
    if line == "":
        break
    text += " " + line

# Нормализуем слова
words = []
for w in text.split():
    clean = ""
    for ch in w.lower():
        if ch.isalpha() or ch == "'":
            clean += ch
    if clean:
        words.append(clean)

# Проверка похожести
def similar(a, b):
    if len(a) <= 1 or len(b) <= 1:
        return False
    if len(a) == len(b):
        diff = 0
        for i in range(len(a)):
            if a[i] != b[i]:
                diff += 1
        return diff == 1
    if len(a) + 1 == len(b):
        return b == a + 'e' or b == a + 's'
    if len(b) + 1 == len(a):
        return a == b + 'e' or a == b + 's'
    return False

# Уникальные слова
unique = []
for w in words:
    if w not in unique:
        unique.append(w)

# Создаем группы
groups = []
for w in unique:
    groups.append([w])

# Объединяем их
changed = True
while changed:
    changed = False
    i = 0
    while i < len(groups):
        j = i + 1
        while j < len(groups):
            merge = False
            for wi in groups[i]:
                for wj in groups[j]:
                    if similar(wi, wj):
                        merge = True
                        break
                if merge:
                    break
            if merge:
                for w in groups[j]:
                    if w not in groups[i]:
                        groups[i].append(w)
                groups.pop(j)
                changed = True
            else:
                j += 1
        i += 1

# Представители
word_to_rep = {}
for group in groups:
    rep = group[0]
    for w in group:
        if w < rep:
            rep = w
    for w in group:
        word_to_rep[w] = rep

# Считаем частоту
freq = {}
for i in range(len(words)):
    cur = words[i]
    if cur not in word_to_rep:
        continue
    rep = word_to_rep[cur]
    found = False
    # Соседи слева
    left = max(0, i - K)
    for j in range(left, i):
        if words[j] in word_to_rep and word_to_rep[words[j]] == rep:
            found = True
            break
    # Соседи справа
    if not found:
        right = min(len(words), i + K + 1)
        for j in range(i + 1, right):
            if words[j] in word_to_rep and word_to_rep[words[j]] == rep:
                found = True
                break
    if found:
        freq[rep] = freq.get(rep, 0) + 1

# Вывод
res = []
for r, c in freq.items():
    res.append((c, r))

# Сортировка
for i in range(len(res)):
    for j in range(i + 1, len(res)):
        if res[i][0] < res[j][0] or (res[i][0] == res[j][0] and res[i][1] > res[j][1]):
            res[i], res[j] = res[j], res[i]

for c, r in res:
    print(f"{r}: {c}")