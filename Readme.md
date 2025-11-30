Sápi Orsolya M01FHI

A program egy hangulatnapló, amely lehetővé teszi a felhasználónak,
hogy naponta elmentse a hangulatát egy CSV fájlba, majd ezekből különböző
statisztikákat számoljon. A hangulatnapló képes új bejegyzéseket rögzíteni,
listázni a korábbi adatokat, valamint kiszámolni néhány alapvető mutatót.
 
Modulok és függvények:
main
tkinter (hangulat.py)
    ment             "a felhasználó által beírt adatokat CSV-be menti"
    frissit_lista    "beolvassa és kiírja a korábbi hangulatbejegyzéseket a képernyőre"
    statisztikak     "új ablakban megjeleníti a számított statisztikákat"
csv_modul
    mentes_csv      "hozzáad egy bejegyzést a CSV fájlhoz"
    olvas_csv       "visszaadja az összes bejegyzést listában"
    olvas_dict      "visszaadja az összes bejegyzést DictReader-rel"
    so_csv_fajl     "külön csv fájlba menti a bejegyzéseket"
sajat_SO
    osszeg_so       "Összeadja a CSV-ben található hangulatértékeket, és visszaadja az összegüket és a darabszámot."

Osztály és metódusai:
SzamoloSO
    __init__            "példány létrehozása"
    _betolt             "beolvasás CSV-ből"
    atlag_hangulat      "átlag számítása"
    legjobb_nap         "legjobb nap meghatározása"
    legrosszabb_nap     "legrosszabb nap meghatározása"
