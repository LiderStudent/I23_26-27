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

##### Модуль `sqlite3`

SQLite хранит всю базу данных в одном локальном файле (например, `users.db`). Устанавливать библиотеку отдельно не нужно - достаточно написать `import sqlite3`.

Основные шаги при работе с базой:

1. **Подключиться** к файлу: `conn = sqlite3.connect("users.db")`. Если файла ещё нет, Python создаст его автоматически.
2. **Создать курсор** (объект для отправки SQL-запросов): `cursor = conn.cursor()`.
3. **Выполнить запрос**: `cursor.execute("SQL-ЗАПРОС")`.
4. **Сохранить изменения** (для `CREATE`, `INSERT`, `UPDATE`, `DELETE`): `conn.commit()`.
5. **Получить результат** (для `SELECT`): `cursor.fetchone()` (одна строка в виде кортежа или `None`, если ничего не найдено).
6. **Закрыть соединение**: `conn.close()` (лучше делать это в блоке `finally`, чтобы файл БД не остался заблокированным при ошибке).

##### Защита запросов: знаки `?` вместо f-строк

В SQL-запросы **никогда** нельзя подставлять текст из `Entry` напрямую через f-строки (это открывает уязвимость SQL-инъекции). Всегда передавайте значения вторым аргументом в виде кортежа:

```python
# Правильно:
cursor.execute(
    "SELECT id FROM users WHERE login = ? AND password = ?",
    (login, password),
)

```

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
3. Если логин уже занят, SQLite из-за ограничения `UNIQUE` выбросит исключение `sqlite3.IntegrityError` - перехватим его и покажем понятное сообщение пользователю.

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

> **Проверка:** Введите логин и пароль и нажмите «Регистрация» - появится окно «Успех». Попробуйте нажать ещё раз с тем же логином - программа должна сообщить, что пользователь уже существует.

---

#### Шаг 4. Кнопка «Войти»
При нажатии на «Войти» ищем запись в таблице с точно такими же логином и паролем с помощью `SELECT`. Если `cursor.fetchone()` вернул кортеж - пользователь найден; если вернул `None` - данные неверные.

**Что делаем:**
1. Добавьте метод `login` в класс `AuthApp`:
   ```python
   def login(self):
     """Проверяет логин и пароль в базе данных."""
     login = self.entry_login.get().strip()
     password = self.entry_password.get().strip()

     if not login or not password:
       messagebox.showwarning("Ошибка", "Введите логин и пароль!")
       return

     conn = sqlite3.connect(self.db_name)
     try:
       cursor = conn.cursor()
       cursor.execute(
           "SELECT id FROM users WHERE login = ? AND password = ?",
           (login, password),
       )
       user = cursor.fetchone()
     finally:
       conn.close()

     if user:
       messagebox.showinfo("Вход выполнен", f"Добро пожаловать, {login}!")
     else:
       messagebox.showerror("Ошибка", "Неверный логин или пароль!")```

2. В `__init__` привяжите метод к кнопке `self.btn_login`, добавив параметр `command=self.login`.

> **Проверка:** Перезапустите скрипт, введите ранее зарегистрированные данные и нажмите «Войти» - программа поприветствует вас. Попробуйте ввести неправильный пароль - появится сообщение об ошибке.

---

### Задания для самостоятельной работы

#### Задание 1. Переключатель «Показать пароль»

Добавьте под полем пароля флажок `tk.Checkbutton` с текстом «Показать пароль». При установке галочки меняйте параметр поля ввода на `show=""` (текст виден), а при снятии - возвращайте `show="*"`.

#### Задание 2. Личный кабинет после входа (`tk.Toplevel`)

При успешном входе вместо простого `messagebox.showinfo`:

1. Скройте окно авторизации с помощью `self.root.withdraw()`.
2. Откройте новое окно `tk.Toplevel(self.root)` с приветствием `«Привет, {login}!»` и кнопкой «Выйти из аккаунта».
3. При нажатии «Выйти» закрывайте личный кабинет (`.destroy()`), очищайте поле пароля и возвращайте окно входа через `self.root.deiconify()`.

#### Задание 3. Минимальная длина 

 Сохраняйте в таблицу при регистрации и проверяйте при входе уже не сам пароль, а результат `self.hash_password(password)`. *(После этого удалите старый файл `users.db`, чтобы протестировать регистрацию заново).*

#### Задание 4. Смена пароля или удаление аккаунта
Добавьте в личный кабинет (из Задания 2) кнопку **«Удалить аккаунт»**, которая запрашивает подтверждение через `messagebox.askyesno(...)`, выполняет SQL-запрос `DELETE FROM users WHERE login = ?` и возвращает пользователя на экран входа.

---