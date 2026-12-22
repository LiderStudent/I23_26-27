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

---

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

---

#### Шаг 3. Кнопка «Регистрация»

При нажатии на «Регистрация» программа должна:

1. Проверить, что оба поля не пустые.
2. Попробовать вставить строку в таблицу командой `INSERT INTO users (login, password) VALUES (?, ?)`.
3. Если логин уже занят, SQLite из-за ограничения `UNIQUE` выбросит исключение `sqlite3.IntegrityError` — перехватим его и покажем понятное сообщение пользователю.

**Что делаем:**

1. Добавьте метод `register` в класс `AuthApp`:
```python
def register(self):
  """Добавляет нового пользователя в таблицу users."""
  login = self.entry_login.get().strip()
  password = self.entry_password.get().strip()

  if not login or not password:
    messagebox.showwarning("Ошибка", "Заполните логин и пароль!")
    return

  conn = sqlite3.connect(self.db_name)
  try:
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (login, password) VALUES (?, ?)",
        (login, password),
    )
    conn.commit()
    messagebox.showinfo(
        "Успех", f"Пользователь «{login}» зарегистрирован!"
    )
    self.entry_password.delete(0, tk.END)
  except sqlite3.IntegrityError:
    messagebox.showerror(
        "Ошибка", "Пользователь с таким логином уже существует!"
    )
  finally:
    conn.close()
```

2. В `__init__` привяжите метод к кнопке `self.btn_register`, добавив параметр `command=self.register`.

> **Проверка:** Введите логин и пароль и нажмите «Регистрация» — появится окно «Успех». Попробуйте нажать ещё раз с тем же логином — программа должна сообщить, что пользователь уже существует.

---