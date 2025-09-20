from tkinter import *
root = Tk()
root.geometry("400x300")
root.title("main")
root.configure(bg="light blue")

def topwin():
    top = Toplevel()
    top.geometry("400x300")
    top.title("toplevel")
    top.configure(bg="light green")

    l2 = Label(top,text = "This is the TopLevel")
    l2.pack()
    top.mainloop()  

l1 = Label(root,text = "This is my root window")
btn = Button(root, text="Click me!!", command=topwin)
l1.pack()
btn.pack()
root.mainloop()         
