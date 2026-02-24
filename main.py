`python
# ----------------------------------------------------------------------
# ЗАДАЧА: Найти группы похожих слов и подсчитать их контекстную частоту
# ----------------------------------------------------------------------

# Считываем радиус контекстного окна
context_radius = int(input().strip())

# Считываем весь текст до пустой строки
full_text = ""
while True:
    line = input().strip()
    if line == "":
        break
    full_text += " " + line

# ----------------------------------------------------------------------
# Нормализация слов: приводим к нижнему регистру, оставляем только буквы и апострофы
# ----------------------------------------------------------------------
raw_words = full_text.split()
normalized_words = []          # все слова текста в нормализованном виде (с повторами)

for raw_word in raw_words:
    clean_word = ""
    for character in raw_word.lower():
        if character.isalpha() or character == "'":
            clean_word += character
    if clean_word:               # если после очистки слово не пустое
        normalized_words.append(clean_word)

# ----------------------------------------------------------------------
# Функция проверки похожести двух слов (по правилам из условия)
# ----------------------------------------------------------------------
def are_words_similar(word1, word2):
    # Слова длины 1 не участвуют в сравнении на похожесть
    if len(word1) <= 1 or len(word2) <= 1:
        return False

    # Правило 1: одинаковая длина, отличаются ровно в одной букве
    if len(word1) == len(word2):
        differences = 0
        for i in range(len(word1)):
            if word1[i] != word2[i]:
                differences += 1
        return differences == 1

    # Правило 2: добавление или удаление 'e' или 's' в конце
    if len(word1) + 1 == len(word2):
        return word2 == word1 + 'e' or word2 == word1 + 's'
    if len(word2) + 1 == len(word1):
        return word1 == word2 + 'e' or word1 == word2 + 's'

    return False

# ----------------------------------------------------------------------
# Формируем список уникальных слов (без повторов) для построения групп
# ----------------------------------------------------------------------
unique_words = []
for word in normalized_words:
    if word not in unique_words:
        unique_words.append(word)

# ----------------------------------------------------------------------
# Строим группы похожих слов простым способом:
# 1) Каждое уникальное слово помещаем в отдельную группу
# 2) Многократно проходим по группам и объединяем их, если находим похожие слова
# ----------------------------------------------------------------------
word_groups = []                 # список групп, каждая группа – список слов
for word in unique_words:
    word_groups.append([word])

groups_merged = True
while groups_merged:
    groups_merged = False
    group_index = 0
    while group_index < len(word_groups):
        next_index = group_index + 1
        while next_index < len(word_groups):
            need_merge = False
            # Проверяем, есть ли хотя бы одна пара похожих слов между двумя группами
            for word_from_first in word_groups[group_index]:
                for word_from_second in word_groups[next_index]:
                    if are_words_similar(word_from_first, word_from_second):
                        need_merge = True
                        break
                if need_merge:
                    break

            if need_merge:
                # Объединяем вторую группу в первую
                for word in word_groups[next_index]:
                    if word not in word_groups[group_index]:
                        word_groups[group_index].append(word)
                # Удаляем объединённую группу
                word_groups.pop(next_index)
                groups_merged = True
            else:
                next_index += 1
        group_index += 1
    # ----------------------------------------------------------------------
# Для каждой группы определяем представителя – лексикографически минимальное слово
# Создаём словарь: каждое слово → представитель своей группы
# ----------------------------------------------------------------------
word_to_representative = {}
for group in word_groups:
    # Находим минимальное слово в группе
    representative = group[0]
    for word in group:
        if word < representative:
            representative = word
    # Запоминаем для всех слов группы
    for word in group:
        word_to_representative[word] = representative

# ----------------------------------------------------------------------
# Подсчёт контекстной частоты для каждой группы
# ----------------------------------------------------------------------
group_frequency = {}             # представитель -> сколько раз слова группы встречаются рядом с соседом из той же группы

total_words = len(normalized_words)
for position in range(total_words):
    current_word = normalized_words[position]
    if current_word not in word_to_representative:
        continue                 # слово не входит ни в одну группу (возможно, длина 1, но не имеет похожих)

    rep = word_to_representative[current_word]
    found_neighbor = False

    # Проверяем соседей слева (в пределах context_radius)
    left_bound = max(0, position - context_radius)
    for neighbor_pos in range(left_bound, position):
        neighbor_word = normalized_words[neighbor_pos]
        if neighbor_word in word_to_representative and word_to_representative[neighbor_word] == rep:
            found_neighbor = True
            break

    # Если слева не нашли, проверяем соседей справа
    if not found_neighbor:
        right_bound = min(total_words, position + context_radius + 1)
        for neighbor_pos in range(position + 1, right_bound):
            neighbor_word = normalized_words[neighbor_pos]
            if neighbor_word in word_to_representative and word_to_representative[neighbor_word] == rep:
                found_neighbor = True
                break

    if found_neighbor:
        group_frequency[rep] = group_frequency.get(rep, 0) + 1

# ----------------------------------------------------------------------
# Формируем список результатов и сортируем:
#   - по убыванию частоты
#   - при равной частоте по алфавиту представителя
# ----------------------------------------------------------------------
results = []
for representative, frequency in group_frequency.items():
    results.append((frequency, representative))

# Сортировка пузырьком для наглядности (можно заменить на встроенную, но оставим простую)
for i in range(len(results)):
    for j in range(i + 1, len(results)):
        # Сравниваем по частоте (больше – выше), при равенстве – по алфавиту (меньше – выше)
        if (results[i][0] < results[j][0]) or \
           (results[i][0] == results[j][0] and results[i][1] > results[j][1]):
            results[i], results[j] = results[j], results[i]

# ----------------------------------------------------------------------
# Вывод результатов в требуемом формате
# ----------------------------------------------------------------------
for frequency, representative in results:
    print(f"{representative}: {frequency}")
`