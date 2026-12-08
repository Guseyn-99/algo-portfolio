# ОП.04 · Основы алгоритмизации и программирования

Учебное портфолио: решения алгоритмических задач, тестирование, измерения времени и памяти, анализ сложности.

| | |
|---|---|
| Автор | Гасанов Гусейн |
| Группа | 11/2-РПО-25/1 |
| Учебный год | 2026/2027 |
| Язык | Python 3.12 |

## Работы курса

| № | Тема | Материалы |
|---|---|---|
| 01 | Алгоритмы вокруг нас | [Отчёт](homework/01-algorithms-around-us/homework_01.md) |
| 02 | Сложность и O-нотация | [Работа](homework/02-complexity/README.md) · [Ответы](homework/02-complexity/answers.py) · [Ограничения](homework/02-complexity/limits.md) · [Приёмка](homework/02-complexity/acceptance.md) |
| 03 | Замеры времени и памяти | [Отчёт](homework/03-measurements/homework_03.md) |
| 04 | Два указателя | [Условие](practice/04-two-pointers/README.md) · [Код](practice/04-two-pointers/solution_04.py) · [Отчёт](practice/04-two-pointers/homework_04.md) |
| 05 | Скользящее окно | [Условие](practice/05-fixed-sliding-window/README.md) · [Код](practice/05-fixed-sliding-window/solution_05.py) · [Отчёт](practice/05-fixed-sliding-window/homework_05.md) |
| 06 | Алгоритмическое собеседование | [Отчёт](research/06-interview-analysis/homework_06.md) |
| 07 | Алгоритмы в системах | [Код](research/07-algorithms-in-systems/git_hash_07.py) · [Отчёт](research/07-algorithms-in-systems/homework_07.md) |
| 08 | Сложность по замерам | [Замеры](research/08-complexity-measurements/measure_08.py) · [Графики](research/08-complexity-measurements/plot_08.py) · [Отчёт](research/08-complexity-measurements/homework_08.md) |
| 09 | Шесть решений | [Контрпримеры](homework/09-six-solutions/counterexamples_09.py) · [Отчёт](homework/09-six-solutions/homework_09.md) |
| 10 | Трассировка на бумаге | [Отчёт](homework/10-paper-tracing/homework_10.md) |

Разделы: [Домашние задания](homework/README.md) · [Практические работы](practice/README.md) · [Исследования](research/README.md).


## Дополнительные работы

| Работа | Материалы |
|---|---|
| Одна задача — восемь решений | [8 задач, код, замеры и отчёты](practical_eight_solutions/README.md) |
| Практикум собеседований | [Отчёты](praktikum_sobes/) |
| Практикум Python | [Отчёты](praktikum_python_sobes/) |
| Практикум 5.7 — выбор алгоритма под ограничения | [Отчёт](praktikum_5_7/report.md) |


### Практикум 5.7 — выбор алгоритма под ограничения

- [Отчёт по задачам А и Б](praktikum_5_7/report.md)
- [Экспериментальные замеры](praktikum_5_7/zamer.py)
- [Автоматические тесты](praktikum_5_7/test_variantov.py)

### Практикум — разбор Python-собеседований

| Вариант | Тема | Отчёт |
|---|---|---|
| А | Проверка скобок | [Отчёт](praktikum_python_sobes/otchet_A_skobki_python.md) |
| Б | Фильтрация объявлений | [Отчёт](praktikum_python_sobes/otchet_B_filtry_python.md) |
| В | LRU-кэш и связный список | [Отчёт](praktikum_python_sobes/otchet_V_lru_spisok.md) |


### Исследование трёх алгоритмов

| Алгоритм | Время | Память | Отчёт |
|---|---|---|---|
| Алгоритм Луна | O(n) | O(1) | [Открыть](lessons/algorithms/10-алгоритм-луна.md) |
| Алгоритм Кадана | O(n) | O(1) | [Открыть](lessons/algorithms/26-алгоритм-кадана.md) |
| Двоичный поиск | O(log n) | O(1) | [Открыть](lessons/algorithms/21-двоичныи-поиск.md) |

В отчётах рассмотрены назначение алгоритмов, принцип работы,
псевдокод, реализация на Python, сложность, граничные случаи
и практическое применение.


## Запуск

Из корня репозитория (PowerShell, Python 3.12 через uv):

```powershell
uv run --python 3.12 --no-project --with-requirements requirements.txt python -m pytest practice/04-two-pointers -q
```

Для другой работы укажите её директорию. Команды замеров и необходимые файлы описаны в README соответствующего задания.

## Материалы курса

[Лекции](lectures/README.md) · [Материалы](materials/README.md) · [Тесты и контрольные](exams/README.md) · [Как сдавать](docs/SUBMIT.md) · [Обновление материалов](docs/UPDATES.md)
