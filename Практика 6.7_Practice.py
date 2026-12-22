# ============================================================
# Практическое задание 6.7
# «pandas + seaborn: построение разных типов графиков»
# ============================================================

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# --- Шаг 1: загрузка датасета ---
titanic = pd.read_csv('titanic.csv', sep=',')

# --- Шаг 2: создание датафрейма ---
df = pd.DataFrame(titanic)

# --- Шаг 3: возрастные диапазоны (4 квартиля) ---
df['Age_Range'] = pd.qcut(df['Age'], 4)
print("Возрастные диапазоны:")
print(df['Age_Range'].value_counts().sort_index())

# --- Шаг 4: barplot — доля выживших по возрастным диапазонам ---
plt.figure(figsize=(10, 6))
sns.barplot(x='Age_Range', y='Survived', data=df)
plt.title('Доля выживших по возрастным диапазонам')
plt.xlabel('Возрастной диапазон')
plt.ylabel('Доля выживших')
plt.xticks(rotation=15)

# Сохраняем график
plt.savefig('6.7_barplot.png', dpi=100, bbox_inches='tight')
print("\nГрафик сохранён в 6.7_barplot.png")
plt.show()