from tkinter import *
from tkinter.ttk import *

window = Tk()
window.title('Equations')
window.geometry('400x400')

def equation():
    value1 = int(Number1.get())
    value2 = String1.get()
    value3 = int(Number2.get())
    value4 = ''

    if value2 == '+':
        value4 = value1 + value3

    elif value2 == '-':
        value4 = value1 - value3

    elif value2 == '*':
        value4 = value1 * value3

    elif value2 == '/':
        value4 = value1 / value3

    label1.configure(text=value4)
    

Num1 = IntVar()
Number1 = Combobox(window,textvariable=Num1,width=3)
Number1.place(x=50 , y=100)
Number1['values']=tuple(range(10))

Str1 = StringVar()
String1 = Combobox(window,textvariable=Str1,width=3)
String1.place(x=100 , y=100)
String1['values']=('+','-','*','/')

Num2 = IntVar()
Number2 = Combobox(window,textvariable=Num2,width=3)
Number2.place(x=150 , y=100)
Number2['values']=tuple(range(10))

button1 = Button(window,text='=',command=equation,width=5)
button1.place(x=200,y=100)

label1 = Label(window,text='answer')
label1.place(x=250,y=100)

window.mainloop()