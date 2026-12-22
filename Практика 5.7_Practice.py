import sqlite3

# Создаём подключение к файлу базы данных (он создастся автоматически)
conn = sqlite3.connect('my_database.db')

# Создаём курсор для выполнения SQL-запросов
cursor = conn.cursor()

# Создаём таблицу
cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT,
        mark INTEGER
    )
''')

# Вставляем данные
cursor.execute("INSERT INTO students (name, mark) VALUES ('Ilya', 5)")
cursor.execute("INSERT INTO students (name, mark) VALUES ('Galina', 4)")
cursor.execute("INSERT INTO students (name, mark) VALUES ('Igor', 3)")

# Сохраняем изменения
conn.commit()

# Читаем данные
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Закрываем соединение
conn.close()