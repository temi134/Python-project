from tkinter import *
from tkinter.ttk import *

window = Tk()
window.title('')
window.geometry('400x400')

turn = 'x'
count = 0

def reset():
    global turn , count
    button1.configure(text='')
    button2.configure(text='')
    button3.configure(text='')
    button4.configure(text='')
    button5.configure(text='')
    button6.configure(text='')
    button7.configure(text='')
    button8.configure(text='')
    button9.configure(text='')
    turn = 'x'
    count = 0
    label1.configure(text='Winner?')

def win():
    if button1.cget('text') == button2.cget('text') == button3.cget('text') != '':
        label1.configure(text=button1.cget('text')+' wins')
        window.after(1000, reset)
        

    if button4.cget('text') == button5.cget('text') == button6.cget('text') != '':
        label1.configure(text=button4.cget('text')+' wins')
        window.after(1000, reset)

    if button7.cget('text') == button8.cget('text') == button9.cget('text') != '':
        label1.configure(text=button7.cget('text')+' wins')
        window.after(1000, reset)

    if button3.cget('text') == button5.cget('text') == button7.cget('text') != '':
        label1.configure(text=button3.cget('text')+' wins')
        window.after(1000, reset)

    if button1.cget('text') == button5.cget('text') == button9.cget('text') != '':
        label1.configure(text=button1.cget('text')+' wins')
        window.after(1000, reset)

    if button1.cget('text') == button4.cget('text') == button7.cget('text') != '':
        label1.configure(text=button1.cget('text')+' wins')
        window.after(1000, reset)

    if button2.cget('text') == button5.cget('text') == button8.cget('text') != '':
        label1.configure(text=button2.cget('text')+' wins')
        window.after(1000, reset)

    if button3.cget('text') == button6.cget('text') == button9.cget('text') != '':
        label1.configure(text=button1.cget('text')+' wins')
        window.after(1000, reset)

    if count == 9:
        label1.configure(text='it is a draw')
        window.after(1000, reset)


def B1():
    global turn
    global count
    if button1.cget('text') == '':
        button1.configure(text=turn)
        if turn == 'x':
            turn= 'o'

        elif turn == 'o':
            turn = 'x'
        count = count + 1

        win()



def B2():
    global turn , count
    if button2.cget('text')== '':
        button2.configure(text=turn)
        if turn =='x':
            turn = 'o'
        elif turn =='o':
            turn = 'x'
        count = count + 1
        win()

def B3():
    global turn , count
    if button3.cget('text')== '':
        button3.configure(text=turn)
        if turn =='x':
            turn = 'o'
        elif turn =='o':
            turn = 'x'
        count = count + 1
        win()

def B4():
    global turn , count
    if button4.cget('text')== '':
        button4.configure(text=turn)
        if turn =='x':
            turn = 'o'
        elif turn =='o':
            turn = 'x'
        count = count + 1
        win()

def B5():
    global turn , count
    if button5.cget('text')== '':
        button5.configure(text=turn)
        if turn =='x':
            turn = 'o'
        elif turn =='o':
            turn = 'x'
        count = count + 1
        win()

def B6():
    global turn , count
    if button6.cget('text')== '':
        button6.configure(text=turn)
        if turn =='x':
            turn = 'o'
        elif turn =='o':
            turn = 'x'
        count = count + 1
        win()

def B7():
    global turn , count
    if button7.cget('text')== '':
        button7.configure(text=turn)
        if turn =='x':
            turn = 'o'
        elif turn =='o':
            turn = 'x'
        count = count + 1
        win()

def B8():
    global turn , count
    if button8.cget('text')== '':
        button8.configure(text=turn)
        if turn =='x':
            turn = 'o'
        elif turn =='o':
            turn = 'x'
        count = count + 1
        win()

def B9():
    global turn
    global count
    if button9.cget('text')== '':
        button9.configure(text=turn)
        if turn =='x':
            turn = 'o'
        elif turn =='o':
            turn = 'x'
        count = count + 1
        win()
        

button1 = Button(window,text='', command= B1)
button1.grid(row=0,column=0)

button2 = Button(window,text='',command = B2)
button2.grid(row=0,column=1)

button3 = Button(window,text='',command= B3)
button3.grid(row=0,column=2)

button4 = Button(window,text='',command =B4)
button4.grid(row=1,column=0)

button5 = Button(window,text='',command= B5)
button5.grid(row=1,column=1)

button6 = Button(window,text='', command= B6)
button6.grid(row=1,column=2)

button7 = Button(window,text='',command= B7)
button7.grid(row=2,column=0)

button8 = Button(window,text='',command=B8)
button8.grid(row=2,column=1)

button9 = Button(window,text='',command=B9)
button9.grid(row=2,column=2)

label1 = Label(window,text='Winner?')
label1.place(x=250,y=250)
window.mainloop()