
import turtle as t
import math as m
import random as r
import time

# Ekran sozlamalari
s = t.Screen()
s.setup(1000, 800)
s.bgcolor("black")
s.title("Robiya ❤️")
s.tracer(0)

# Orqa fon
bg = t.Turtle()
bg.hideturtle()
bg.speed(0)
bg.penup()

# Oq yulduzlar
for i in range(300):

    x = r.randint(-490, 490)
    y = r.randint(-390, 390)

    # Yurak ichini toza qoldirish
    if (x / 310)**2 + (y / 340)**2 < 1:
        continue

    bg.goto(x, y)

    bg.dot(
        r.choice([1, 1, 2, 2, 3, 4]),
        "white"
    )

# Kattaroq porloq yulduzlar
for i in range(15):

    x = r.randint(-470, 470)
    y = r.randint(-370, 370)

    if (x / 330)**2 + (y / 350)**2 < 1:
        continue

    size = r.randint(3, 7)

    bg.color("white")
    bg.width(1)

    bg.penup()
    bg.goto(x - size, y)
    bg.pendown()
    bg.goto(x + size, y)

    bg.penup()
    bg.goto(x, y - size)
    bg.pendown()
    bg.goto(x, y + size)

    bg.penup()
    bg.goto(x, y)
    bg.dot(3, "white")

s.update()

# Yurak chizuvchi
t.hideturtle()
t.speed(0)

# Ism yozuvchi
name = t.Turtle()
name.hideturtle()
name.speed(0)
name.penup()

ism = "Robiya"

# Yurakni 4 marta ustma-ust chizish
for cycle in range(4):

    for i in range(320):

        a = 2 * m.pi * i / 320

        x0 = 16 * (m.sin(a) ** 3) * 17

        y0 = (
            13 * m.cos(a)
            - 5 * m.cos(2 * a)
            - 2 * m.cos(3 * a)
            - m.cos(4 * a)
        ) * 17

        L = r.uniform(0.15, 0.5)

        x1 = x0 * (1 - L)
        y1 = y0 * (1 - L)

        for j in range(10):

            f = j / 10

            red = 1 - 0.6 * f
            green = 0.7 * (1 - f)
            blue = 0.8 * (1 - f)

            t.pencolor(red, green, blue)
            t.width(2)

            t.penup()
            t.goto(x0, y0)
            t.pendown()

            t.goto(
                x0 + (x1 - x0) * f,
                y0 + (y1 - y0) * f
            )

        # Ism birinchi chizilishda yoziladi
        if cycle == 0 and i % 35 == 0:

            index = min(
                i // 35 + 1,
                len(ism)
            )

            name.clear()

            # Ismning soyasi
            name.color("#80002a")
            name.goto(2, -37)

            name.write(
                ism[:index],
                align="center",
                font=("Georgia", 42, "bold italic")
            )

            # Asosiy yozuv
            name.color("#ff80b5")
            name.goto(0, -35)

            name.write(
                ism[:index],
                align="center",
                font=("Georgia", 42, "bold italic")
            )

        s.update()
        time.sleep(0.008)

    time.sleep(0.3)

# Yakuniy natija
s.update()
t.done()
