import tkinter as tk
from tkinter import messagebox
import csv_modul
import sajat_SO as SO
import csv
from datetime import datetime

def ment():
    nap = datetime.now().strftime("%Y-%m-%d")
    hangulat = hangulat_bemenet.get()
    megjegyzes = megjegyzes_bemenet.get()
    if not hangulat.isdigit() or int(hangulat) < 1 or int(hangulat) > 10:
        messagebox.showerror("Hiba", "A hangulat legyen 1-10 között!")
        return
    csv_modul.mentes_csv([nap, hangulat, megjegyzes])
    frissit_lista()
    hangulat_bemenet.set("")
    megjegyzes_bemenet.set("")

def frissit_lista():
    bejegyzesek = csv_modul.olvas_csv()
    lista_szoveg = ""
    for sor in bejegyzesek:
        if len(sor) < 2:
            continue
        megjegyzes = sor[2] if len(sor) > 2 else ""
        lista_szoveg += f"{sor[0]}: Hangulat {sor[1]}, Megjegyzés: {megjegyzes}\n"
    lista_cimke.config(text=lista_szoveg)

def statisztikak():
    szamolo = SO.SzamoloSo()
    atlag = szamolo.atlag_hangulat()
    legjobb = szamolo.legjobb_nap()
    legrosszabb = szamolo.legrosszabb_nap()

    statisztika_szoveg = f"Átlag hangulat: {atlag:.2f}\n"
    if legjobb:
        statisztika_szoveg += f"Legjobb nap: {legjobb[0]}, Hangulat: {legjobb[1]}\n"
    if legrosszabb:
        statisztika_szoveg += f"Legrosszabb nap: {legrosszabb[0]}, Hangulat: {legrosszabb[1]}"

    messagebox.showinfo("Statisztikák", statisztika_szoveg)

root = tk.Tk()
root.title("Hangulatnapló")
root.geometry("600x400")

tk.Label(root, text="Hangulat (1-10):").grid(row=0, column=0, padx=10, pady=10)
hangulat_bemenet = tk.StringVar()
tk.Entry(root, textvariable=hangulat_bemenet, width=5).grid(row=0, column=1)
tk.Label(root, text="Milyen napja van?").grid(row=1, column=0, padx=10, pady=10)
megjegyzes_bemenet = tk.StringVar()
tk.Entry(root, textvariable=megjegyzes_bemenet, width=40).grid(row=1, column=1, columnspan=3)

tk.Button(root, text="Mentés CSV-be", command=ment, bg="yellow").grid(row=2, column=0, pady=10)
tk.Button(root, text="Kilépés", command=root.destroy, bg="red").grid(row=2, column=1, pady=10)
tk.Button(root, text="Statisztikák", command=statisztikak, bg="lightblue").grid(row=2, column=2, pady=10)
tk.Button(root, text="Saját CSV létrehozása", command=csv_modul.so_csv_fajl).grid(row=2, column=4, pady=10)

lista_cimke = tk.Label(root, text="...", justify="left")
lista_cimke.grid(row=3, column=0, columnspan=4)

frissit_lista()
root.mainloop()
