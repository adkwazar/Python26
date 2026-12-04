import tkinter as tk
import math

def oblicz():
     a = float(entry_a.get())
     wynik.config(text=f"heh")

# Okiekno
okno = tk.Tk()
okno.title("oKIENKO :)")
okno.geometry("350x300")

#Komentarz przed polami do wpisania
tk.Label(okno, text="Komentarz").pack(pady=10)

#a
tk.Label(okno, text="a:").pack()
entry_a = tk.Entry(okno)
entry_a.pack()


#Przycisk zeby policzyć
tk.Button(okno, text="Oblicz ", command=oblicz).pack(pady=15)

#Uzyskany wymik
wynik = tk.Label(okno, text="", justify="left")
wynik.pack()

okno.mainloop()
