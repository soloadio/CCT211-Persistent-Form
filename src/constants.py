from tkinter import font

textcolour1 = "#000000"
textcolour2 = "#D5D5D5"
appwidth = 393
appheight = 852

fonts = {}

def load_fonts():
    fonts["h1"] = font.Font(family="Cal Sans", size=36, weight="normal")
    fonts["h2"] = font.Font(family="Cal Sans", size=24, weight="normal")
    fonts["text"] = font.Font(family="Cal Sans", size=16, weight="normal")
    fonts["smalltext"] = font.Font(family="Cal Sans", size=12, weight="normal")