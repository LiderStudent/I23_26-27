### Графический редактор «Мини-Paint» на `tk.Canvas`

В этой работе вы познакомитесь с виджетом **`tk.Canvas`** (холст) и обработкой событий мыши, чтобы создать собственный графический редактор с выбором цвета, регулировкой толщины кисти, ластиком и очисткой экрана.

---

### Новые инструменты для работы

#### 1. Холст `tk.Canvas` и система координат

`Canvas` - это область для рисования графических примитивов (линий, кругов, прямоугольников, текста).

* Начало координат `(0, 0)` находится в **верхнем левом углу** холста.
* Ось `X` направлена вправо, ось `Y` - вниз.

Основные методы холста:

```python
# Нарисовать линию от (x1, y1) до (x2, y2) со скруглёнными краями
canvas.create_line(x1, y1, x2, y2, fill="black", width=5, capstyle=tk.ROUND)

# Нарисовать овал/круг внутри прямоугольника с углами (x1, y1) и (x2, y2)
canvas.create_oval(x1, y1, x2, y2, fill="red", outline="black")

# Полностью очистить холст
canvas.delete("all")

```

*(Параметр `capstyle=tk.ROUND` делает края толстой линии круглыми - без него при быстром движении мыши линия будет выглядеть как набор отдельных прямоугольников).*

#### 2. События мыши и объект `event`

Чтобы отслеживать действия мыши на холсте, используется метод `.bind(событие, метод)`:

* `"<Button-1>"` - нажатие левой кнопки мыши.
* `"<B1-Motion>"` - перемещение мыши с зажатой левой кнопкой.
* `"<ButtonRelease-1>"` - отпускание левой кнопки мыши.

При срабатывании любого из этих событий Tkinter автоматически передаёт в ваш метод объект **`event`**, в котором записаны текущие координаты курсора: `event.x` и `event.y`.

#### 3. Системная палитра цветов (`colorchooser`)

В Tkinter встроен готовый диалог выбора цвета:

```python
from tkinter import colorchooser

# Открывает окно палитры и возвращает кортеж: ((R, G, B), '#hex_код')
color = colorchooser.askcolor(title="Выберите цвет")
if color[1]:  # Проверяем, что пользователь не нажал «Отмена»
  selected_color = color[1]

```

---

### Пошаговая сборка редактора

Создайте файл `mini_paint.py` и реализуйте приложение внутри класса `MiniPaintApp`.

#### Шаг 1. Окно, панель инструментов и холст

Разделим окно на две части с помощью `pack()`: сверху - панель инструментов (`tk.Frame`), снизу - белый холст (`tk.Canvas`), занимающий всё оставшееся пространство.

```python
import tkinter as tk
from tkinter import colorchooser


class MiniPaintApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Мини-Paint")
    self.root.geometry("800x600")
    self.root.config(bg="#e2e8f0")

    # Параметры кисти по умолчанию
    self.brush_color = "#000000"
    self.brush_size = 5
    self.bg_color = "#ffffff"

    # Координаты предыдущей точки курсора
    self.last_x = None
    self.last_y = None

    # 1. Верхняя панель инструментов
    self.toolbar = tk.Frame(self.root, bg="#cbd5e1", padx=10, pady=8)
    self.toolbar.pack(side="top", fill="x")

    # 2. Холст для рисования
    self.canvas = tk.Canvas(
        self.root,
        bg=self.bg_color,
        cursor="crosshair",  # Курсор в виде перекрестия
        highlightthickness=0,
    )
    self.canvas.pack(fill="both", expand=True, padx=10, pady=10)


if __name__ == "__main__":
  root = tk.Tk()
  app = MiniPaintApp(root)
  root.mainloop()

```

> **Проверка:** Запустите скрипт. Должно открыться окно с серой верхней панелью и большим белым холстом.

---

#### Шаг 2. Логика плавного рисования

Если просто рисовать точки в координатах `(event.x, event.y)`, при быстром движении мыши между ними будут оставаться пустые разрывы. Чтобы линия была непрерывной, мы будем запоминать предыдущую точку `(self.last_x, self.last_y)` и соединять её отрезком с текущей позицией курсора.

**Что делаем:**

1. В конце `__init__` привязываем три события мыши к холсту `self.canvas`.
2. Добавляем методы `start_draw`, `draw` и `stop_draw`.

```python
        # Внутри __init__ после создания self.canvas:
        self.canvas.bind("<Button-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw)
        self.canvas.bind("<ButtonRelease-1>", self.stop_draw)

    def start_draw(self, event):
      """Запоминаем начальную точку при нажатии кнопки мыши."""
      self.last_x = event.x
      self.last_y = event.y

    def draw(self, event):
      """Рисуем линию от прошлой точки до текущей при движении мыши."""
      if self.last_x is not None and self.last_y is not None:
        self.canvas.create_line(
            self.last_x,
            self.last_y,
            event.x,
            event.y,
            fill=self.brush_color,
            width=self.brush_size,
            capstyle=tk.ROUND,
            smooth=True,
        )
        # Обновляем координаты последней точки
        self.last_x = event.x
        self.last_y = event.y

    def stop_draw(self, event):
      """Сбрасываем координаты при отпускании кнопки мыши."""
      self.last_x = None
      self.last_y = None

```

> **Проверка:** Запустите программу и поводите мышью по холсту с зажатой левой кнопкой - должна рисоваться плавная чёрная линия.

---

#### Шаг 3. Добавляем инструменты на панель управления

Добавим на `self.toolbar` кнопки выбора цвета, ластик, очистку холста и ползунок `tk.Scale` для изменения толщины линии.

**Что делаем:**

1. Размещаем элементы внутри `self.toolbar` с помощью `.pack(side="left", padx=5)`.
2. Описываем методы `choose_color`, `use_eraser`, `change_size` и `clear_canvas`.

```python
        # Внутри __init__ после создания self.toolbar:
        self.btn_color = tk.Button(
            self.toolbar,
            text="Цвет кисти",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="#ffffff",
            bd=0,
            padx=12,
            pady=5,
            command=self.choose_color,
        )
        self.btn_color.pack(side="left", padx=5)

        self.btn_eraser = tk.Button(
            self.toolbar,
            text="Ластик",
            font=("Arial", 10, "bold"),
            bg="#f8fafc",
            fg="#0f172a",
            bd=0,
            padx=12,
            pady=5,
            command=self.use_eraser,
        )
        self.btn_eraser.pack(side="left", padx=5)

        tk.Label(
            self.toolbar,
            text="Толщина:",
            font=("Arial", 10),
            bg="#cbd5e1",
            fg="#0f172a",
        ).pack(side="left", padx=(15, 5))

        self.size_scale = tk.Scale(
            self.toolbar,
            from_=1,
            to=30,
            orient="horizontal",
            bg="#cbd5e1",
            highlightthickness=0,
            command=self.change_size,
        )
        self.size_scale.set(self.brush_size)
        self.size_scale.pack(side="left", padx=5)

        self.btn_clear = tk.Button(
            self.toolbar,
            text="Очистить всё",
            font=("Arial", 10, "bold"),
            bg="#ef4444",
            fg="#ffffff",
            bd=0,
            padx=12,
            pady=5,
            command=self.clear_canvas,
        )
        self.btn_clear.pack(side="right", padx=5)

```

И добавляем методы управления в класс `MiniPaintApp`:

```python
    def choose_color(self):
      color = colorchooser.askcolor(
          color=self.brush_color, title="Выберите цвет"
      )
      if color[1]:
        self.brush_color = color[1]
        self.btn_color.config(bg=self.brush_color)

    def use_eraser(self):
      """Ластик - это кисть, рисующая цветом фона холста."""
      self.brush_color = self.bg_color

    def change_size(self, value):
      """Ползунок Scale автоматически передаёт текущее значение в виде строки."""
      self.brush_size = int(value)

    def clear_canvas(self):
      self.canvas.delete("all")

```

---

### Задания для самостоятельной работы

#### Задание 1. Быстрая палитра цветов

Открывать окно `colorchooser` каждый раз при смене цвета долго. Добавьте прямо на панель инструментов `self.toolbar` ряд из 5 маленьких цветных кнопок-квадратов (`width=2`) для быстрого переключения (например: чёрный, красный, синий, зелёный, жёлтый). При нажатии на любую из них `self.brush_color` должен сразу меняться на соответствующий цвет.

#### Задание 2. Инструмент «Штамп» (рисование фигур по правой кнопке мыши)

Привяжите к холсту нажатие правой кнопки мыши `"<Button-3>"`. При клике правой кнопкой в точке `(event.x, event.y)` должен рисоваться закрашенный круг (`create_oval`) радиусом `self.brush_size * 2` текущего цвета кисти.
*Подсказка: координаты прямоугольника для круга с центром `(x, y)` и радиусом `r` задаются так: `(x - r, y - r, x + r, y + r)`.*

#### Задание 3. Заливка фона холста

Добавьте на панель кнопку **«Цвет фона»**. При нажатии открывается `colorchooser`, выбранный цвет сохраняется в `self.bg_color` и применяется к холсту через `self.canvas.config(bg=self.bg_color)`.
*Обратите внимание: так как `use_eraser` использует `self.bg_color`, ластик автоматически продолжит стирать корректно на новом фоне!*

#### Задание 4. Горячие клавиши

Привяжите к главному окну `self.root` управление с клавиатуры:

* Нажатие клавиши `c` (`"<c>"` и `"<C>"`) - очищает холст.
* Нажатие клавиш `"<plus>"` (или `"<equal>"`) и `"<minus>"` - увеличивает или уменьшает толщину кисти на 2 единицы и обновляет положение ползунка `self.size_scale.set(self.brush_size)`.