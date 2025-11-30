import os
import json
import turtle
from gl_f1api import gl_convert_laptime, gl_max_q3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
COLOR_FILE = os.path.join(BASE_DIR, "team_colors.json")

with open(COLOR_FILE, "r", encoding="utf-8") as f:
    TEAM_COLORS = json.load(f)

class GLRaceVisualizer:
    def __init__(self):
        self.bar = turtle.Turtle(visible=False)
        self.bar.speed(0)
        self.bar.pensize(5)

        self.text = turtle.Turtle(visible=False)
        self.text.color("cyan")
        self.text.speed(0)

        self.btn = turtle.Turtle(visible=False)
        self.btn.speed(0)
        self.btn.penup()

        self.refresh_button = (-260, 230, 150, 40)
        self.prev_button = (-100, 230, 150, 40)
        self.next_button = (60, 230, 150, 40)
        self.quit_button = (220, 230, 150, 40)

        self.draw_buttons()

    def draw_button(self, x, y, w, h, label, color):
        self.btn.goto(x, y)
        self.btn.pendown()
        self.btn.fillcolor(color)
        self.btn.begin_fill()
        for _ in range(2):
            self.btn.forward(w)
            self.btn.left(90)
            self.btn.forward(h)
            self.btn.left(90)
        self.btn.end_fill()
        self.btn.penup()
        self.btn.goto(x + w / 2, y + 5)
        self.btn.write(label, align="center", font=("Arial", 12, "bold"))

    def draw_buttons(self):
        self.btn.clear()
        self.draw_button(*self.refresh_button, "Frissítés", "#2ecc71")
        self.draw_button(*self.prev_button, "Előző", "#3498db")
        self.draw_button(*self.next_button, "Következő", "#9b59b6")
        self.draw_button(*self.quit_button, "Kilépés", "#e74c3c")

    def hit_button(self, x, y):
        for name, (bx, by, bw, bh) in {
            "refresh": self.refresh_button,
            "prev": self.prev_button,
            "next": self.next_button,
            "quit": self.quit_button,
        }.items():
            if bx <= x <= bx + bw and by <= y <= by + bh:
                return name
        return None

    def show_status(self, msg):
        self.text.clear()
        self.text.goto(-280, 190)
        self.text.write(msg, align="left", font=("Arial", 14, "normal"))

    def draw_chart(self, race, results):
        self.bar.clear()
        title = f"{race.get('raceName')} - {race.get('Circuit', {}).get('circuitName')}"
        self.text.goto(-280, 160)
        self.text.write(title, align="left", font=("Arial", 14, "bold"))

        fastest = gl_max_q3(results)
        y = 110

        for r in results[:10]:
            name = r["name"]
            q3 = r["q3"]
            team = r["team"]

            color = TEAM_COLORS.get(team, "white")
            self.bar.color(color)

            if q3:
                t = gl_convert_laptime(q3)
                length = int((fastest / t) * 300)  
            else:
                length = 20

            self.bar.penup()
            self.bar.goto(-250, y)
            self.bar.setheading(0)
            self.bar.pendown()
            self.bar.forward(length)

            self.bar.penup()
            self.bar.goto(-250 + length + 10, y - 8)
            self.bar.write(
                f"{name} - Q3: {q3 or 'N/A'}", align="left", font=("Arial", 11, "normal")
            )
            y -= 40
