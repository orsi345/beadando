import csv

def mentes_csv(bejegyzes, fajlnev="hangulat.csv"):
    with open(fajlnev, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(bejegyzes)

def olvas_csv(fajlnev="hangulat.csv"):
    eredmenyek = []
    try:
        with open(fajlnev, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            for sor in reader:
                eredmenyek.append(sor)
    except FileNotFoundError:
        pass
    return eredmenyek

def olvas_dict(fajlnev="hangulat.csv"):
    eredmenyek = []
    try:
        with open(fajlnev, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file, fieldnames=["nap", "hangulat", "megjegyzes"])
            for sor in reader:
                eredmenyek.append(sor)
    except FileNotFoundError:
        pass
    return eredmenyek

from tkinter import messagebox
def so_csv_fajl(uj_fajl="sajat_hangulat.csv"):
    bejegyzesek = olvas_csv()
    if not bejegyzesek:
        messagebox.showwarning("Figyelem", "Nincs mit menteni!")
        return
    with open(uj_fajl, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)
        writer.writerows(bejegyzesek)
    messagebox.showinfo("Kész", f"{uj_fajl} elkészült!")

