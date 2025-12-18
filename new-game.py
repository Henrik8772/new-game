import tkinter as tk
import math

game = tk.Tk()
game.title("Calculator")

# ----- DISPLAYEN -----
display_text = tk.StringVar()

display_box = tk.Entry(
    game,
    textvariable=display_text,
    font=("Arial", 24),
    justify="right",
    bd=10
)
display_box.pack(fill="x", padx=10, pady=10)

# ----- KNAP RAMEN -----
button_frame = tk.Frame(game)
button_frame.pack(expand=True, fill="both", padx=10, pady=10)

for i in range(5):
    button_frame.columnconfigure(i, weight=1)
    button_frame.rowconfigure(i, weight=1)

# ----- FUNKTIONERNA -----


def add_to_display(value):
    display_text.set(display_text.get() + value)


def clear_display():
    display_text.set("")


def calculate():
    try:
        expression = display_text.get()

        # Byter ut symbolerna med rätt python ekvation
        expression = expression.replace("÷", "/")
        expression = expression.replace("^", "**")
        # De två under fungerar inte som de ska, måste fixa det nästa gång
        expression = expression.replace("√", "math.sqrt")
        expression = expression.replace("log", "math.log10")

        result = eval(expression)
        display_text.set(str(result))
    except:
        display_text.set("Error")


# ----- KNAPPARNA -----
btn_font = ("Arial", 18)

buttons = [
    ("C", 0, 0), ("√", 0, 1), ("^", 0, 2), ("÷", 0, 3),
    ("1", 1, 0), ("2", 1, 1), ("3", 1, 2), ("*", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("-", 2, 3),
    ("7", 3, 0), ("8", 3, 1), ("9", 3, 2), ("+", 3, 3),
    ("log", 4, 0), ("0", 4, 1), (".", 4, 2), ("=", 4, 3),
]

for text, row, col in buttons:
    if text == "C":
        cmd = clear_display
    elif text == "=":
        cmd = calculate
    else:
        def cmd(t=text): return add_to_display(t)

    tk.Button(
        button_frame,
        text=text,
        font=btn_font,
        command=cmd
    ).grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

game.mainloop()
