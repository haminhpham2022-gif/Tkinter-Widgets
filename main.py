from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

window = Tk()
window.title('My Photo Album')
window.geometry('400x420')

title = Label(window, text='My Photo Album', fg='white', bg='purple', width=40)
title.pack(pady=10)
image_file = Image.open('lotus.avif') 
image_file = image_file.resize((300,180))
photo = ImageTk.PhotoImage(image_file)
pic = Label(window, image=photo)
pic.pack(pady=5)

def show_message():
    messagebox.showinfo('Great!', 'You clicked the photo')
msg_btn = Button(window, text='Click', bg='blue', fg='white', command=show_message)
msg_btn.pack(pady=5)

def show_details():
    top = Toplevel()
    top.title('Photo Details')
    top.geometry('200x120')
    info = Label(top, text='Taken on 5th June 2026')
    info.pack(pady=10)
    place = Label(top, text='Location: New York')
    place.pack()
    top.mainloop()

details_btn = Button(window, text='Details', bg='green', fg='white', command=show_details)
details_btn.pack(pady=5)

window.mainloop()