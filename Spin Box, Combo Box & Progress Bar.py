import tkinter as tk
from tkinter import ttk

def getValueSB4():
    print(f'Current selected value is {spinBox4.get()}')

def getValueCB1(event):
    print(f'Current selected value is {comboBox1.get()}')

def startProgress():
    progressBar1.start()

def endProgress():
    progressBar1.stop()

window = tk.Tk()
window.geometry('800x800')
window.title('Spin Box, Combo Box & Progress Bar')

spinBox1 = tk.Spinbox(window, from_= 0, to = 50, font = ('Verdana', 20))
spinBox1.pack(pady = 20)

spinBox2 = tk.Spinbox(window, from_= 0, to = 50, increment = 0.1, font = ('Verdana', 20))
spinBox2.pack(pady = 20)

spinBox3 = tk.Spinbox(window, from_= 0, to = 50, state = 'readonly', font = ('Verdana', 20))
spinBox3.pack(pady = 20)

spinBox4 = tk.Spinbox(window, values=('Chocolate', 'Mint', 'Vanilla', 'Biscoff'), font = ('Verdana', 20), command = getValueSB4)
spinBox4.pack(pady = 20)

comboBox1 = ttk.Combobox(window, values = ['Chocolate', 'Mint', 'Vanilla', 'Biscoff', 'Strawberry'], state = 'readonly', font = ('Verdana', 20))
comboBox1.pack(pady = 20)

#BINDING MOUSE CLICK EVENT TO COMBO-BOX
comboBox1.bind('<<ComboboxSelected>>', getValueCB1)

progressBar1 = ttk.Progressbar(window, length = 350, orient = 'horizontal', mode = 'indeterminate')
#progressBar1['value'] = 10
progressBar1.pack(pady = 20)

start = tk.Button(window, text = 'START', command = startProgress)
start.pack(pady = 20)

end = tk.Button(window, text = 'END', command = endProgress)
end.pack(pady = 20)

window.mainloop()