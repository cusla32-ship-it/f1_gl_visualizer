# F1 GL Visualizer - Gombár László - UOKLAT

Egyszerű Turtle-alapú grafikus program, amely az OpenF1/Ergast API legutóbbi F1 időmérő eredményeit lekéri, majd az első 10 pilóta Q3 idejét csapatonként színezett oszlopdiagramon mutatja. A lekérés külön szálon fut, így a felület nem fagy le.

## Követelmények
- Python 3.10+
- Internetelérés az API-hoz
- Könyvtárak: `requests` (a `turtle` a standard könyvtár része)

## Telepítés és futtatás
1. Függőség telepítése: `pip install requests`
2. Indítás: `python main.py`

## Irányítás a felületen
- `Frissítés`: újra lekéri és kirajzolja az aktuális oldal időmérő eredményeit.
- `Előző` / `Következő`: lapozás 10 futamonként az API-ban elérhető versenyek között.
- `Kilépés`: bezárja az ablakot és kilép a programból.

## Adatmegjelenítés
- A csík hossza a Q3 idő arányát mutatja a leggyorsabb körhöz képest.
- Ha nincs Q3 ideje a pilótának, rövid alapcsík jelenik meg.
- Csapat-színek a `team_colors.json` fájlból kerülnek beolvasásra.

## Fájlok
- `main.py` – belépési pont, gombkezelés, háttérszál indítása az adatlekéréshez.
- `gl_f1api.py` – Ergast API-lekérés és az adatok rendezése.
- `gl_turtle_draw.py` – rajzolás Turtle-lel, gombok és diagram megjelenítése.
- `team_colors.json` – csapatszínek a diagramhoz.


