import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.geometry('800x800')

messagebox.showinfo('Information', 'This is a ShowInfo Box')
messagebox.showwarning('Warning', 'This is a ShowWarning Box')
messagebox.showerror('Error', 'This is a ShowError Box')

response = messagebox.askquestion('Question', 'Do you want to continue?')
print(response)

response2 = messagebox.askyesnocancel('Yes, No, Cancel', 'Do you want to continue?')
print(response2)

window.mainloop()