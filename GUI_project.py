from tkinter import *
from tkinter import messagebox
from tkinter import ttk

root = Tk()
root.title("Entry Form")
# root.geometry("600x300")
#variables
st=StringVar()
Cls=StringVar(value="None")
gender=StringVar(value="male")



L1 = Label(root, text="Entry Form",font=("Comic Sans MS", 30, "bold"),fg="darkblue")
L1.grid(row=0, column=0, columnspan=2)

L2=Label(root,text="Enter Roll Number",font=("Times New Roman", 20))
L2.grid(row=3,column=0,padx=10,pady=10 )
roll=Spinbox(root,from_=1,to=50)
roll.grid(row=3,column=1,columnspan=2)

#class
L3=Label(root,text="Select your class",font=("Times New Roman", 20))
L3.grid(row=2,column=0,padx=10,pady=10)
Class=ttk.Combobox(root,values=["None","7","8","9","10","11","12"])
Class.grid(row=2,column=1)

#username
L4= Label(root, text="Enter username:",font=("Times New Roman", 20))
L4.grid(row=1, column=0, padx=10, pady=10)
username = Entry(root, font=("Times New Roman", 20, "bold"))
username.grid(row=1, column=1, padx=10, pady=10)

# Gender
L5 = Label(root, text="Select Gender!", font=("Times New Roman", 20))
L5.grid(row=4, column=0,columnspan=2, pady=10)
m = Radiobutton(root,text="Male",font=("Times New Roman", 17))
m.grid(row=5, column=0)
f=Radiobutton(root,text="Female",font=("Times New Roman",20))
f.grid(row=5,column=1)



root.mainloop()