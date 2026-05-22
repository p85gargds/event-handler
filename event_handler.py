# import the library
from tkinter import *
#create a window
window = Tk()
window.title("Event Handler")
window.geometry('400x400')
# event handler for keypress
def handle_keypress(event):
    """print the character associated to the key pressed"""
    print(event.char)
# bind keypress event to handle_keypress()
window.bind('<KeyPress>', handle_keypress)
# event handler for button click
def handle_click(event):
    print("\n the button was clicked!")
button = Button(text="click me!")
button.pack()
# bind click event to handle_click()
button.bind("<Button-1>", handle_click)
# start the GUI event loop
window.mainloop()