# ============================================================
# Практическое задание 6.6
# «Введение в библиотеку seaborn»
# ============================================================

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# --- Шаг 1: загрузка датасета ---
titanic = pd.read_csv('titanic.csv', sep=',')

# --- Шаг 2: создание датафрейма ---
df = pd.DataFrame(titanic)

# --- Шаг 3: catplot — выжившие/погибшие по полу и классу ---
g = sns.catplot(x='Sex', hue='Survived', kind='count', col='Pclass', data=df)

# Сохраняем график в файл (для GitHub)
g.savefig('6.6_catplot.png', dpi=100, bbox_inches='tight')
print("График сохранён в 6.6_catplot.png")

# Если запускаешь в Jupyter — график появится под ячейкой автоматически
plt.show()