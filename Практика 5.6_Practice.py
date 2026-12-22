# ============================================================
# Практическое задание 5.6
# «Необычный текст: JavaScript Object Notation»
# ============================================================

import json

# --- Шаг 1: создаём JSON-объект (словарь) ---
students_template = ['Ilya', 'Galina', 'Igor']
marks_template = [1, 2, 3]
to_json = {'students': students_template, 'marks': marks_template}

# --- Шаг 2: выводим переменную ---
print(to_json)
# {'students': ['Ilya', 'Galina', 'Igor'], 'marks': [1, 2, 3]}

# --- Бонус: сохраняем в настоящий JSON-файл ---
with open('to_json.json', 'w', encoding='utf-8') as f:
    json.dump(to_json, f, ensure_ascii=False, indent=2)

print("\nФайл to_json.json создан.")

# --- Бонус: читаем обратно ---
with open('to_json.json', 'r', encoding='utf-8') as f:
    loaded = json.load(f)
print("Прочитано из файла:", loaded)