import tkinter as tk

window = tk.Tk()
window.geometry('800x800')

topFrame = tk.Frame(window, bg = 'yellow', borderwidth = 5, relief= 'solid')
topFrame.pack(side = 'top', fill = tk.X)

label1 = tk.Label(topFrame, text = 'THIS IS THE TOP FRAME', font = ('Calibri', 20))
label1.pack()

bottomFrame = tk.Frame(window, bg = 'orange', borderwidth = 5, relief = 'solid')
bottomFrame.pack(expand = True, fill = 'both')

leftFrame = tk.Frame(bottomFrame, bg = 'red', borderwidth = 5, relief = 'groove')
leftFrame.pack(side = 'left', expand = True, fill = 'both', padx = 20, pady = 20)

leftLabel = tk.Label(leftFrame, text = 'THIS IS THE LEFT FRAME', font = ('Calibri', 20))
leftLabel.pack()

rightFrame = tk.Frame(bottomFrame, bg = 'green', borderwidth = 5, relief = 'groove')
rightFrame.pack(side = 'right', expand = True, fill = 'both', padx = 20, pady = 20)

rightLabel = tk.Label(rightFrame, text = 'THIS IS THE RIGHT FRAME', font = ('Calibri', 20))
rightLabel.pack()

window.mainloop()

