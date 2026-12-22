# ============================================================
# Практическое задание 6.5
# «pandas: обработка данных (groupby + mean)»
# ============================================================

import numpy as np
import pandas as pd

# --- Шаг 1: загрузка датасета ---
titanic = pd.read_csv('titanic.csv', sep=',')

# --- Шаг 2: создание датафрейма ---
df = pd.DataFrame(titanic)

# --- Шаг 3: доля выживших по порту ---
survival_by_port = df.groupby('Embarked')['Survived'].mean()
print(survival_by_port)

print("\nОкруглённо:")
print(survival_by_port.round(2))