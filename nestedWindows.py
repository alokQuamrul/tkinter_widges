# Import necessary libraries
from tkinter import *
 
# Setting up Main Window
window = Tk()
window.geometry("400x300")
window.title("Nested Windows")


# Function to open New (Top Level) Window
def second_win():
	# Setting up Top Window
	window2 = Toplevel()
	window2.geometry("180x100")
	window2.title("Second Window")
	# Adding a label widget to Top Window
	l2 = Label(window2, text = "This is another or second window")
	l2.pack()
	window2.mainloop()

# Adding a label and button Widget to Root (Main) Window
l = Label(window, text = "This is root window")
btn = Button(window, text = "Click here to open another window", command = second_win)

# Arranging widgets
l.pack()
btn.pack()

window.mainloop()