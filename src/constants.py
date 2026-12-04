from tkinter import font

textcolour1 = "#000000"
textcolour2 = "#D5D5D5"
bgcolor = "#FFFFFF"
cardcolor = "#E5E5E5"
lightcolor = "#F4F4F4"
appwidth = 393
appheight = 852

fonts = {}

def load_fonts():
    # Negative size makes Tkinter use px sizing
    fonts["h1"] = font.Font(family="Segoe UI", size=-36, weight="normal")
    fonts["h2"] = font.Font(family="Segoe UI", size=-24, weight="normal")
    fonts["text"] = font.Font(family="Segoe UI", size=-16, weight="normal")
    fonts["smalltext"] = font.Font(family="Segoe UI", size=-12, weight="normal")

