#import tkinter for creating GUI apps

import tkinter as tk
from tkinter import filedialog, messagebox

#main window code
root = tk.Tk()
root.title("Simple Text Editor")
root.geometry("800x600")

#Create text area

text = tk.Text(
    root,
    wrap = tk.WORD,
    font =("arial",12)
    )

text.pack(expand=True, fill="both")

#main logic

def new_file():
    text.delete(1.0,tk.END)

def open_new():
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text files","*.txt")]
    )

    if file_path:
        with open(file_path, "r") as file:
            text.delete(1.0,tk.END)
            text.insert(tk.END,file.read())

# save file
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files" , "*.txt")]
    )

    if file_path:
        with open(file_path,"w") as file:
            file.write(text.get(1.0 , tk.END))
    messagebox.showinfo("info", "file saved successfully")


menu = tk.Menu(root)
root.config(menu=menu)
file_menu = tk.Menu(menu)

# add  filemenu to menu bar
menu.add_cascade(label="file", menu= file_menu)

file_menu.add_cascade(label="New", command= new_file)
file_menu.add_cascade(label="Open", command= open_new)
file_menu.add_cascade( label="Save", command= save_file)
file_menu.add_separator()
file_menu.add_cascade(label="Exit", command=root.quit)


#start and kepps the window open

root.mainloop()