from tkinter import *
import tkinter as tk
import requests

GUI = Tk()
GUI.config(background="snow")
GUI.title("😂 Random Joke Generator")
GUI.geometry("700x600")

def get_joke():
    r = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(r)

    if response.status_code == 200:
        data = response.json()
        if "setup" in data and "punchline" in data:
            setup = data["setup"]
            punchline = data["punchline"]
            joke_label.config(text=f"{setup}\n\n{punchline}")

title = Label(GUI, text="😂 Random Joke Generator 🤣", bg="white", fg="navy", font=("times", 40, "bold"))
title.place(x=40, y=100)

get_button = Button(GUI, text="Get a Joke", bg="white", fg="navy", font=("times", 30, "bold"), command=get_joke)
get_button.place(x=240, y=250)

joke_label = Label(GUI, text="", bg="white", fg="black", wraplength=600, justify="center", font=("times", 20, "bold"))
joke_label.place(x=100, y=350)

GUI.mainloop()
