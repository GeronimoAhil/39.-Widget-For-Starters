from tkinter import *
import math

root = Tk()
root.title('Getting started with widgets.')
root.geometry('400 x 300')

lbl = Label(text="Hey There!", fg = "White", bg = "#072F5F")
name_lbl = Label(text = "Enter the two numbers.", bg = "#3895D3")
entry1 = Entry()
entry2 = Entry()

def display():
    n1 = entry1.get()
    n2 = entry2.get()
    global message
    message = "The product of the two numbers is: "
    product = n1*n2
    text_box.insert(END, message)
    text_box.insert(END, product)

text_box = Text(height = 3)

btn = Button(text = "begin", command = display, height = 1, bg = "#1261A0", fg = "White")
lbl.pack()
name_lbl.pack()
entry1.pack()
entry2.pack()
btn.pack()
text_box.pack()

root.mainloop()