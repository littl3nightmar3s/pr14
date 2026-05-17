from tkinter import *
from tkinter import messagebox

class IceCreamStand:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.flavors = ["ванильное", "шоколадное", "клубничное"]
        self.types = ["На палочке", "Мягкое"]

    def add_flavor(self, flavor):
        if flavor and flavor not in self.flavors:
            self.flavors.append(flavor)
            return True
        return False

    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)
            return True
        return False

    def has_flavor(self, flavor):
        return flavor in self.flavors

    def add_type(self, t):
        if t and t not in self.types:
            self.types.append(t)
            return True
        return False

    def remove_type(self, t):
        if t in self.types:
            self.types.remove(t)
            return True
        return False

    def has_type(self, t):
        return t in self.types

cafe = IceCreamStand("холод", "кафе-мороженое")

# окно
root = Tk()
root.title("Управление кафе-мороженым")
root.geometry("500x500")

# сорта
frame_flavors = LabelFrame(root, text="Сорта мороженого", padx=10, pady=5)
frame_flavors.pack(fill="both", padx=20, pady=5)
listbox_flavors = Listbox(frame_flavors, height=6, width=30)
listbox_flavors.pack()

# типы
frame_types = LabelFrame(root, text="Типы мороженого", padx=10, pady=5)
frame_types.pack(fill="both", padx=20, pady=5)
listbox_types = Listbox(frame_types, height=6, width=30)
listbox_types.pack()

def update_flavors():
    listbox_flavors.delete(0, END)
    for f in cafe.flavors:
        listbox_flavors.insert(END, f)

def update_types():
    listbox_types.delete(0, END)
    for t in cafe.types:
        listbox_types.insert(END, t)

update_flavors()
update_types()

# инфа по кафе
frame_info = Frame(root)
frame_info.pack(pady=5)
Label(frame_info, text="Название: " + cafe.restaurant_name).pack()
Label(frame_info, text="Кухня: " + cafe.cuisine_type).pack()

# что добавить
choice = StringVar(value="flavor")
frame_choice = Frame(root)
frame_choice.pack(pady=5)
Radiobutton(frame_choice, text="Добавить сорт", variable=choice, value="flavor").pack(side=LEFT, padx=10)
Radiobutton(frame_choice, text="Добавить тип", variable=choice, value="type").pack(side=LEFT, padx=10)

# поле ввода и кнопки
frame_control = Frame(root)
frame_control.pack(pady=10)
entry = Entry(frame_control, width=30)
entry.grid(row=0, column=0, columnspan=3, pady=5)

def add():
    val = entry.get().strip()
    if not val:
        messagebox.showwarning("Ошибка!", "Введите значение")
        return
    if choice.get() == "flavor":
        if cafe.add_flavor(val):
            update_flavors()
            entry.delete(0, END)
        else:
            messagebox.showwarning("Ошибка!", "Такой сорт уже есть!")
    else:
        if cafe.add_type(val):
            update_types()
            entry.delete(0, END)
        else:
            messagebox.showwarning("Ошибка!", "Такой тип уже есть!")

def remove():
    val = entry.get().strip()
    if not val:
        messagebox.showwarning("Ошибка!", "Введите значение!")
        return
    if choice.get() == "flavor":
        if cafe.remove_flavor(val):
            update_flavors()
            entry.delete(0, END)
        else:
            messagebox.showwarning("Ошибка!", "Такого сорта нет!")
    else:
        if cafe.remove_type(val):
            update_types()
            entry.delete(0, END)
        else:
            messagebox.showwarning("Ошибка!", "Такого типа нет!")

def check():
    val = entry.get().strip()
    if not val:
        messagebox.showwarning("Ошибка!", "Введите значение")
        return
    if choice.get() == "flavor":
        if cafe.has_flavor(val):
            messagebox.showinfo("Результат", f"Сорт '{val}' есть в меню!")
        else:
            messagebox.showinfo("Результат", f"Сорта '{val}' нет в меню.")
    else:
        if cafe.has_type(val):
            messagebox.showinfo("Результат", f"Тип '{val}' есть в меню!")
        else:
            messagebox.showinfo("Результат", f"Типа '{val}' нет в меню.")

Button(frame_control, text="Добавить", command=add, width=10).grid(row=1, column=0, padx=5, pady=2)
Button(frame_control, text="Удалить", command=remove, width=10).grid(row=1, column=1, padx=5, pady=2)
Button(frame_control, text="Проверить", command=check, width=10).grid(row=1, column=2, padx=5, pady=2)

Button(root, text="Готово", command=root.destroy, width=15, bg="lightgray").pack(pady=15)

root.mainloop()