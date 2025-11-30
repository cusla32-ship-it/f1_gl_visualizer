import turtle
import threading
from gl_f1api import gl_fetch_results
from gl_turtle_draw import GLRaceVisualizer

screen = turtle.Screen()
screen.title("Formula–1 Vizualizáció – GL")
screen.bgcolor("black")

vis = GLRaceVisualizer()
OFFSET = 0
LOADING = False


def load_data():
    global LOADING
    try:
        race, results = gl_fetch_results(OFFSET)
        screen.ontimer(lambda: vis.draw_chart(race, results), 0)
        screen.ontimer(lambda: vis.show_status("Kattints egy gombra!"), 0)
    except Exception as exc:
        screen.ontimer(lambda: vis.show_status(f"Hiba: {exc}"), 0)
    LOADING = False


def start_load():
    global LOADING
    if LOADING:
        vis.show_status("Betöltés folyamatban…")
        return
    LOADING = True
    vis.show_status("Adatok lekérése…")
    threading.Thread(target=load_data, daemon=True).start()


def click_handler(x, y):
    global OFFSET
    action = vis.hit_button(x, y)

    if action == "refresh":
        start_load()
    elif action == "next":
        OFFSET += 10
        start_load()
    elif action == "prev":
        OFFSET = max(0, OFFSET - 10)
        start_load()
    elif action == "quit":
        turtle.bye()


screen.onscreenclick(click_handler)
start_load()
screen.mainloop()
