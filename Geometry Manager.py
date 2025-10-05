import tkinter as tk

window = tk.Tk()
window.title('Geometry Management')
window.geometry('800x800')

title = tk.Label(window, text = 'Geometry Management', font = ('Calibri', 30), fg = 'red')
title.place(x = 100, y = 100)

# title = tk.Label(window, text = 'GM', font = ('Calibri', 30), fg = 'red')
# title.grid(row = 1 , column = 1)

# title2 = tk.Label(window, text = 'GM', font = ('Calibri', 30), fg = 'red')
# title2.grid(row = 1 , column = 2, padx = 30)

# title = tk.Label(window, text = 'GM', font = ('Calibri', 30), fg = 'red')
# title.grid(row = 2 , column = 1)

# title2 = tk.Label(window, text = 'Grid M', font = ('Calibri', 30), fg = 'red')
# title2.grid(row = 2 , column = 2, padx = 30)

window.mainloop()