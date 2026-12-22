# ============================================================
# Практическое задание 5.5
# «CSV-файлы»
# ============================================================

import csv

# --- Шаг 1: загрузи titanic.csv в Jupyter через Upload ---

# --- Шаг 2: читаем CSV по строкам ---
with open('titanic.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# --- Бонус: только первые 5 строк ---
print("\n--- Первые 5 строк ---")
with open('titanic.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    for idx, row in enumerate(reader):
        if idx >= 5:
            break
        print(row)