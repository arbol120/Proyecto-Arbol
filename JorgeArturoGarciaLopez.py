import tkinter as tk

root = tk.Tk()
root.geometry('800x600')
root.title('Canvas Demo - figuras geometricas')

canvas = tk.Canvas(root, width=600, height=400, bg='skyblue')
canvas.pack()

canvas.create_rectangle(370,300,430,450, fill="brown", outline="brown")

canvas.create_oval(300,180,500,340, fill="green", outline="green")
canvas.create_oval(320,120,480,280, fill="green", outline="green")
canvas.create_oval(340,70,460,220, fill="green", outline="green")

canvas.create_text(
    (300, 10), 
    text="Árbol-120", 
    fill='black', 
    font='tkDefaeultFont 12')

root.mainloop()