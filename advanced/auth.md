### Форма авторизации 

#### Шаг 1. Вёрстка формы
Шаблон:

```python
import sqlite3
import tkinter as tk

class AuthApp:

  def __init__(self, root):
    


if __name__ == "__main__":
  root = tk.Tk()
  app = AuthApp(root)
  root.mainloop()

```
Создайте виджеты и настройте окно по примеру:

![](img/auth/1.png)

#### Шаг 2. Создание базы данных SQLite и таблицы `users`

Создадим таблицу со столбцами `login` и `password` (а также служебным числовым ключом `id`).

* `IF NOT EXISTS` - не выдавать ошибку, если таблица уже была создана при прошлом запуске.
* `UNIQUE` - запрещает регистрировать два аккаунта с одинаковым логином.
* `NOT NULL` - запрещает сохранять пустые значения (`NULL`).

**Что делаем:**

1. Добавляем метод `init_db` в класс `AuthApp`:
   ```python
   def init_db(self):
     """Создаёт файл БД и таблицу users, если их ещё нет."""
     conn = sqlite3.connect(self.db_name)
     try:
       cursor = conn.cursor()
       cursor.execute("""
               CREATE TABLE IF NOT EXISTS users (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   login TEXT UNIQUE NOT NULL,
                   password TEXT NOT NULL
               )
           """)
       conn.commit()
     finally:
       conn.close()

    ```

2. В начале конструктора `__init__` (до создания виджетов или сразу после настроек окна) сохраняем имя файла БД и вызываем `self.init_db()`:

```python
self.db_name = "users.db"
self.init_db()

```

> **Проверка:** Запустите программу и посмотрите в папку со скриптом - рядом должен появиться файл `users.db`. 

