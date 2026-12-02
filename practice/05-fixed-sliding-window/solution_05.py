
"""Домашнее задание № 5. Скользящее окно фиксированного размера.

Заполните тела функций. Проверка из корня репозитория:

    pytest practice/05-fixed-sliding-window -q

В обеих задачах нет срезов и вызовов sum внутри цикла: окно пересчитывается
сдвигом — плюс пришедший элемент, минус ушедший.
"""


def step_score(steps, k, lower, upper):
    """Задача 1. Очки фитнес-браслета (LeetCode 1176).

    steps[i] — число шагов в день i. Браслет оценивает каждые k дней подряд:
    сумма шагов меньше lower — минус одно очко, больше upper — плюс одно очко,
    от lower до upper включительно — ноль. Вернуть сумму очков по всем окнам.

    1 <= k <= len(steps), lower <= upper.
    Список steps не меняется. Время O(n).
    Пример: step_score([6, 5, 0, 0], 2, 1, 5) == 0.
    """
    window = 0
    for i in range(k):
        window += steps[i]
    score = 0
    for start in range(len(steps) - k + 1):
        if start > 0:
            window += steps[start + k - 1] - steps[start - 1]
        if window < lower:
            score -= 1
        elif window > upper:
            score += 1
    return score


def decrypt(code, k):
    """Задача 2. Кодовый замок (LeetCode 1652).

    code — числа, записанные по кругу: после последнего снова идёт первый.
    Каждое число заменяется одновременно:
      k > 0 — суммой k следующих чисел;
      k < 0 — суммой |k| предыдущих чисел;
      k == 0 — нулём.
    Вернуть новый список, code не меняется.

    В code хотя бы одно число, |k| < len(code).
    Время O(n), память O(1) кроме ответа.
    Пример: decrypt([5, 7, 1, 4], 3) == [12, 10, 16, 13].
    """
    n = len(code)
    if k == 0:
        return [0] * n
    # Границы окна для элемента с индексом 0, правая включительно.
    left = 1 if k > 0 else k
    right = k if k > 0 else -1
    window = 0
    for j in range(left, right + 1):
        window += code[j % n]
    result = [0] * n
    for i in range(n):
        result[i] = window
        window += code[(right + 1) % n] - code[left % n]
        left += 1
        right += 1
    return result
