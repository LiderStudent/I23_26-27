import tkinter as tk

root = tk.Tk()
root.title("Пример grid()")
root.geometry("350x250")

# Делаем 3 столбца и 3 строки одинаковыми по размеру

ent = tk.Entry()
ent.pack(side="top")

fr = tk.Frame()
fr.pack(side="top")

for c in range(3):
  root.columnconfigure(c, weight=c+1)
for r in range(3):
  root.rowconfigure(r, weight=1)

for c in range(3):
  for r in range(3):
    bt = tk.Button(fr)
    bt.grid(row=c,column=r)

lb = tk.Label(root, text="результат")
lb.pack(side="top")

''''''
root.mainloop()

