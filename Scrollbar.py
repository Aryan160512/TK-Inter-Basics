import tkinter as tk

window = tk.Tk()
window.geometry('800x800')

listbox = tk.Listbox(window, font = ('Verdana', 30))
listbox.pack(pady = 20)

for i in range(100):
    listbox.insert(tk.END, f'Item {i}')

scrollbar = tk.Scrollbar(window, orient = tk.VERTICAL)
scrollbar.pack()
scrollbar.config(command = listbox.yview)
listbox.config(yscrollcommand = scrollbar.set)

window.mainloop()