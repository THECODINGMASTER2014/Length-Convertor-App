from tkinter import*

kitty = Tk()
kitty.title("Length Converter App")
kitty.geometry("400x400")

Lbl = Entry(kitty,width=20, borderwidth=5, text="Enter length in Inches")
Lbl.pack()

def convert():
    inches = float(Lbl.get())
    cm = inches * 2.54
    result = Label(kitty, text=f"Your height is {cm} cm")
    result.pack()   

button = Button(kitty, text="Convert Length", command=convert)
button.pack()

kitty.mainloop()