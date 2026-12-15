import tkinter as tk

root = tk.Tk()
root.title("Пример pack()")
root.geometry("350x280")

# 1. Прижата к верху, растянута по ширине (fill="x")
lb = tk.Label(root, text='side="top", fill="x"', bg="#89b4fa", fg="#11111b")
lb.pack(
    side="top", fill="x", padx=10, pady=5, ipady=5
)
lb = tk.Label(root, text='side="top", fill="x"', bg="#89b4fa", fg="#11111b")
lb.pack(
    side="top", fill="x", padx=10, pady=5, ipady=5
)
lb = tk.Label(root, text='side="top", fill="x"', bg="#89b4fa", fg="#11111b")
lb.pack(
    side="top", fill="x", padx=10, pady=5, ipady=5
)

lb = tk.Label(root, text='side="top", fill="x"', bg="#89b4fa", fg="#11111b")
lb.pack(
    side="right", fill="x", padx=10, pady=5, ipady=5
)
lb = tk.Label(root, text='side="top", fill="x"', bg="#89b4fa", fg="#11111b")
lb.pack(
    side="right", fill="x", padx=10, pady=5, ipady=5
)
lb = tk.Label(root, text='side="top", fill="x"', bg="#89b4fa", fg="#11111b")
lb.pack(
    side="right", fill="x", padx=10, pady=5, ipady=5
)

tk.mainloop()