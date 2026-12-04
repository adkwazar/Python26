import tkinter as tk

root = tk.Tk()

def oblicz():
    global a, b, c

    a = float(entry_a.get())
    b = float(entry_b.get())
    c = float(entry_c.get())

def delta():
    oblicz()
    wynik = b**2 - 4*a*c
    l.config(text=f"Delta = {wynik}")

entry_a = tk.Entry(root)
entry_a.pack()

entry_b = tk.Entry(root)
entry_b.pack()

entry_c = tk.Entry(root)
entry_c.pack()

button_delta = tk.Button(root, text="Oblicz delte", command=delta)
button_delta.pack()

l = tk.Label(root, text="Delta = ")
l.pack()

root.mainloop()
