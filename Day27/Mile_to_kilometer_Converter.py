from tkinter import *

window = Tk()
window.title("Mile to Kilometer Converter")
window.minsize(500, 500)
window.config(padx=5, pady=5)

miles_label = Label(text="Miles")
miles_label.grid(row=0, column=2)
miles_label.config(padx=10, pady=10)

equals_label = Label(text="is equal to")
equals_label.grid(row=1, column=0)
equals_label.config(padx=10, pady=10)

km_label = Label(text="km")
km_label.grid(row=1, column=2)
km_label.config(padx=10, pady=10)

converted_label = Label(text=0)
converted_label.grid(row=1, column=1)
converted_label.config(padx=10, pady=10)

input_mile = Entry(width=30)
input_mile.grid(row=0, column=1)

def mile_to_km():
    if input_mile.get() == "":
        input_mile.insert(END, string="Please enter a mile")
    else:
        mile = float(input_mile.get())
        km = round(mile * 1.60934, 2)
        converted_label.config(text=km)

calculate_button = Button(text="Calculate", command=mile_to_km)
calculate_button.grid(row=2, column=1)
calculate_button.config(padx=10, pady=10)

window.mainloop()