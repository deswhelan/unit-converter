from tkinter import *

FONT = ("Arial", 16)

# TODO: stretch - add another converter "mode", e.g. lbs to kg

# configure window
window = Tk()
window.title("Mile to Km Converter")
window.minsize(height=120, width=300)
window.config(padx=25, pady=25)

# add and configure labels
# TODO: stretch - align miles_label and km_label
miles_label = Label(text="Miles", font=FONT)
miles_label.grid(column=3, row=1)

equals_label = Label(text="is equal to", font=FONT)
equals_label.grid(column=1, row=2)

output_label = Label(text=0, font=FONT)
output_label.grid(column=2, row=2)

km_label = Label(text="Km", font=FONT)
km_label.grid(column=3, row=2)

# add and configure input
miles_input = Entry()
# TODO: stretch - grey out text and remove once focussed
miles_input.insert(END, string="Enter miles here")
miles_input.grid(column=2, row=1)

# add and configure Calculate button
def convert_miles_to_km():
    miles = float(miles_input.get())
    km = miles * 1.60934
    output_label.config(text=f"{km}")

calculate_button = Button(text="Calculate", command=convert_miles_to_km)
calculate_button.grid(column=2, row=3)

window.mainloop()