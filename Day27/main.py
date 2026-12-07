from tkinter import *

window = Tk()
window.title("My first GUI window")
window.minsize(width=500, height=300)
window.config(padx=20, pady=20)

#Label
my_label = Label(text="I am a Label", font=("Arial", 10, "bold"))
#my_label.pack()
my_label.grid(row=0, column=0)
my_label.config(padx=20, pady=20)

#Buttons
def button_clicked():
    new_text = input.get()
    my_label.config(text=new_text)

my_button = Button(text="Click me", command=button_clicked)
my_button.grid(row=1, column=1)
my_button.config(padx=20, pady=20)

new_button = Button(text="New button")
new_button.grid(row=0, column=2)
new_button.config(padx=20, pady=20)

#Entry
input = Entry(width=10)
input.grid(row=2, column=3)

window.mainloop()