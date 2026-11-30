from tkinter import *
from tkinter.ttk import *

window = Tk()
window.title('Pizza Menu')
window.geometry('500x400')

def order():
    size = Size.get()
    cheese = Cheese.get()
    topping = Topping.get()

    label4.configure(text='Your Order:')
    label5.configure(text='Size: ' + size)
    label6.configure(text='Cheese: ' + cheese)
    label7.configure(text='Topping: ' + topping)


label1 = Label(window,text='Pizza Menu')
label1.place(x=200,y=20)

label2 = Label(window,text='Choose Size:')
label2.place(x=50,y=80)

Size = Combobox(window,width=12)
Size.place(x=150,y=80)
Size['values'] = ('Small','Medium','Large')


label3 = Label(window,text='Choose Cheese:')
label3.place(x=50,y=130)

Cheese = Combobox(window,width=12)
Cheese.place(x=150,y=130)
Cheese['values'] = ('Mozzarella','Cheddar','Vegan Cheese')

label8 = Label(window,text='Choose Topping:')
label8.place(x=50,y=180)

Topping = Combobox(window,width=12)
Topping.place(x=150,y=180)
Topping['values'] = ('Pepperoni','Mushrooms','Chicken','Pineapple','Olives')

button1 = Button(window,text='Order',command=order,width=10)
button1.place(x=200,y=230)

label4 = Label(window,text='')
label4.place(x=50,y=280)

label5 = Label(window,text='')
label5.place(x=50,y=305)

label6 = Label(window,text='')
label6.place(x=50,y=330)

label7 = Label(window,text='')
label7.place(x=50,y=355)

window.mainloop()
