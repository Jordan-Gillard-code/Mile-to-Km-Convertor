import tkinter

def calculate():
    miles = float(mile_input.get())
    km = miles * 1.60934
    print(km)
    kilometers.config(text=str(round(km,2)))


window = tkinter.Tk()
window.title('Mile to Km Convertor')
window.minsize(width=250, height=150)
window.config(padx=50, pady=25)

widget_padding = 10

#Entry
mile_input = tkinter.Entry(width=10)
mile_input.grid(row=0,column=1)

#Label 1
miles = tkinter.Label(text='Miles', font=('Arial', 12))
miles.grid(row=0, column=2)
miles.config(padx=widget_padding,pady=widget_padding)

#Label 2
my_label2 = tkinter.Label(text='Km', font=('Arial', 12))
my_label2.grid(row=1, column=2)
my_label2.config(padx=widget_padding,pady=widget_padding)

#Label 3
my_label3 = tkinter.Label(text='is equal to', font=('Arial', 12))
my_label3.grid(row=1, column=0)
my_label3.config(padx=widget_padding,pady=widget_padding)

#Label 4
kilometers = tkinter.Label(text='', font=('Arial', 12))
kilometers.grid(row=1, column=1)
kilometers.config(padx=widget_padding,pady=widget_padding)

#Button
button = tkinter.Button(text='Calculate', command=calculate)
button.grid(row=2, column=1)
# button.config(padx=widget_padding,pady=widget_padding)

window.mainloop()