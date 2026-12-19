import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog
import random


SIZE = 8
MINES = 10

buttons = []
mines = []
opened = []
flags = []

game_over = False
first_click = True


# Расстановка мин
def create_mines(row, col):
    while len(mines) < MINES:
        x = random.randint(0, SIZE - 1)
        y = random.randint(0, SIZE - 1)

        if (x, y) not in mines and (x, y) != (row, col):
            mines.append((x, y))


# Подсчет мин вокруг клетки
def count_mines(row, col):
    count = 0

    for x in range(row - 1, row + 2):
        for y in range(col - 1, col + 2):
            if (x, y) in mines:
                count += 1

    return count


def update_info():
    info_label.config(
        text="Мин: " + str(MINES) + "          Флажков: " + str(len(flags))
    )


# Проверка победы
def check_win():
    global game_over

    if len(opened) == SIZE * SIZE - MINES:
        game_over = True

        status_label.config(text="Вы выиграли!", fg="#496b49")

        messagebox.showinfo(
            "Победа",
            "Все безопасные клетки открыты!"
        )


# Отображение мин
def show_mines():
    for row, col in mines:
        buttons[row][col].config(
            text="X",
            bg="#b96e68",
            fg="white",
            relief="sunken"
        )


# Открытие пустых клеток
def open_empty(row, col):
    if row < 0 or row >= SIZE:
        return

    if col < 0 or col >= SIZE:
        return

    if (row, col) in opened:
        return

    if (row, col) in flags:
        return

    if (row, col) in mines:
        return

    opened.append((row, col))

    count = count_mines(row, col)

    buttons[row][col].config(
        bg="#e8e9e3",
        activebackground="#e8e9e3",
        relief="sunken"
    )

    if count > 0:
        if count == 1:
            color = "#45638a"
        elif count == 2:
            color = "#48704b"
        elif count == 3:
            color = "#a34c43"
        elif count == 4:
            color = "#65517d"
        else:
            color = "#674535"

        buttons[row][col].config(
            text=str(count),
            fg=color,
            activeforeground=color
        )

    else:
        buttons[row][col].config(text="")

        for x in range(row - 1, row + 2):
            for y in range(col - 1, col + 2):
                open_empty(x, y)


# Левая кнопка мыши
def open_cell(row, col):
    global game_over
    global first_click

    if game_over:
        return

    if (row, col) in flags:
        return

    if (row, col) in opened:
        return

    if first_click:
        create_mines(row, col)
        first_click = False

    if (row, col) in mines:
        game_over = True

        show_mines()

        buttons[row][col].config(bg="#984c47")

        status_label.config(text="Игра окончена", fg="#984c47")

        messagebox.showinfo(
            "Поражение",
            "Вы попали на мину!"
        )

    else:
        open_empty(row, col)
        check_win()


# Правая кнопка мыши
def set_flag(row, col):
    if game_over:
        return

    if (row, col) in opened:
        return

    if (row, col) in flags:
        flags.remove((row, col))

        buttons[row][col].config(
            text="",
            bg="#8fa592",
            activebackground="#a6b9a7"
        )

    else:
        if len(flags) >= MINES:
            messagebox.showwarning(
                "Внимание",
                "Все флажки уже установлены!"
            )
            return

        flags.append((row, col))

        buttons[row][col].config(
            text="ф",
            fg="#654b28",
            bg="#d9bc83",
            activebackground="#e1ca9e"
        )

    update_info()


# Новая игра
def new_game():
    global game_over
    global first_click

    mines.clear()
    opened.clear()
    flags.clear()

    game_over = False
    first_click = True

    for row in range(SIZE):
        for col in range(SIZE):
            buttons[row][col].config(
                text="",
                bg="#8fa592",
                fg="#303b32",
                activebackground="#a6b9a7",
                activeforeground="#303b32",
                relief="raised"
            )

    update_info()

    status_label.config(
        text="ЛКМ — открыть клетку     |     ПКМ — установить флаг",
        fg="#626b62"
    )


# Настройка размеров окна
def change_size():
    try:
        width = simpledialog.askstring(
            "Размер окна",
            "Введите ширину окна (400–1200):"
        )

        if width is None:
            return

        height = simpledialog.askstring(
            "Размер окна",
            "Введите высоту окна (500–900):"
        )

        if height is None:
            return

        width = int(width)
        height = int(height)

        if width < 400 or width > 1200:
            raise ValueError

        if height < 500 or height > 900:
            raise ValueError

        window.geometry(str(width) + "x" + str(height))

    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Неверно указаны размеры окна.\n\n"
            "Ширина: от 400 до 1200.\n"
            "Высота: от 500 до 900."
        )


def default_size():
    window.geometry("520x610")


def show_rules():
    messagebox.showinfo(
        "Правила игры",
        "Необходимо открыть все клетки, кроме мин.\n\n"
        "Левая кнопка мыши — открыть клетку.\n"
        "Правая кнопка мыши — поставить или снять флаг.\n\n"
        "Число в открытой клетке показывает количество "
        "мин в соседних клетках.\n\n"
        "Если открыть клетку с миной, игра закончится."
    )


def about():
    messagebox.showinfo(
        "О программе",
        "Сапёр\n\n"
        "Размер поля: 8 x 8\n"
        "Количество мин: 10\n\n"
        "Лабораторная работа №3\n"
        "Python, Tkinter"
    )


# Основное окно
window = tk.Tk()

window.title("Сапёр")
window.geometry("520x610")
window.minsize(400, 500)
window.resizable(True, True)
window.config(bg="#f0f0eb")


# Меню
menu = tk.Menu(window)
window.config(menu=menu)

game_menu = tk.Menu(menu, tearoff=0)

game_menu.add_command(
    label="Новая игра",
    command=new_game
)

game_menu.add_separator()

game_menu.add_command(
    label="Выход",
    command=window.destroy
)

menu.add_cascade(label="Игра", menu=game_menu)


settings_menu = tk.Menu(menu, tearoff=0)

settings_menu.add_command(
    label="Изменить размер окна",
    command=change_size
)

settings_menu.add_command(
    label="Стандартный размер",
    command=default_size
)

menu.add_cascade(label="Настройки", menu=settings_menu)


help_menu = tk.Menu(menu, tearoff=0)

help_menu.add_command(
    label="Правила игры",
    command=show_rules
)

help_menu.add_command(
    label="О программе",
    command=about
)

menu.add_cascade(label="Справка", menu=help_menu)


# Заголовок
title_label = tk.Label(
    window,
    text="Сапёр",
    font=("Segoe UI", 21, "bold"),
    bg="#f0f0eb",
    fg="#364b3b"
)

title_label.pack(pady=(10, 5))


# Верхняя панель
top_panel = tk.Frame(
    window,
    bg="#f0f0eb"
)

top_panel.pack(fill="x", padx=18, pady=8)


info_label = tk.Label(
    top_panel,
    text="",
    font=("Segoe UI", 12),
    bg="#f0f0eb",
    fg="#414b42"
)

info_label.pack(side="left")


new_button = tk.Button(
    top_panel,
    text="Новая игра",
    font=("Segoe UI", 11),
    bg="#607d68",
    fg="white",
    activebackground="#76927d",
    activeforeground="white",
    relief="flat",
    padx=14,
    pady=4,
    cursor="hand2",
    command=new_game
)

new_button.pack(side="right")


# Нижняя надпись
status_label = tk.Label(
    window,
    text="",
    font=("Segoe UI", 10),
    bg="#f0f0eb",
    fg="#626b62"
)

status_label.pack(side="bottom", pady=12)


# Игровое поле
field = tk.Frame(
    window,
    bg="#bec8bc",
    bd=2,
    relief="sunken"
)

field.pack(
    fill="both",
    expand=True,
    padx=18,
    pady=8
)


# Создание клеток
for row in range(SIZE):
    line = []

    field.rowconfigure(row, weight=1)
    field.columnconfigure(row, weight=1)

    for col in range(SIZE):
        button = tk.Button(
            field,
            text="",
            width=2,
            height=1,
            font=("Segoe UI", 14, "bold"),
            bg="#8fa592",
            fg="#303b32",
            activebackground="#a6b9a7",
            bd=2,
            relief="raised",
            cursor="hand2",
            command=lambda r=row, c=col: open_cell(r, c)
        )

        button.grid(
            row=row,
            column=col,
            sticky="nsew",
            padx=1,
            pady=1
        )

        button.bind(
            "<Button-3>",
            lambda event, r=row, c=col: set_flag(r, c)
        )

        line.append(button)

    buttons.append(line)


new_game()

window.mainloop()