import tkinter as tk 

root = tk.Tk()
root.title("GUI")  
root.geometry("300x200")     

def on_button_click():
    label.config(text="Доброго времени суток!")  


label = tk.Label(root, text="Жмякнуть сюда")  
label.pack(pady=20)  

button = tk.Button(root, text="Смело жми", command=on_button_click)  
button.pack()

root.mainloop()
