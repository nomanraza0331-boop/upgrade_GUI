
from tkinter import *
from tkinter import messagebox
from tkinter import ttk


root = Tk()
L16=Label(root,text="Ragistration form!",font=("MV Boli",30),fg="Dark blue")
L16.grid(row=0,column=0,columnspan=2)

# with open("Data.txt","w")as f1:
#     pass



def submit_form():
    g=""
    if gender.get()=="male":
        g="male"
    elif gender.get()=="female":
        g="female"
    else:
        g="other"

    # Get input values
    name = username.get()
    email = Email.get()
    mobile_no = mobile.get()
    password = Pass.get()
    confirm_password = verify_password.get()

    # Get selected skills
    Skills = ""

    if p.get() == 1:
        Skills+=","+"Python"
    if sq.get() == 1:
        Skills+=","+"SQL"
    if j.get() == 1:
        Skills+=","+"Java"
    if js.get() == 1:
        Skills+=","+"Javascript"

    s=""
    s+=username.get()+"\t"+gender.get()+"\t"+mobile.get()+"\t"+Pass.get()+"\t"+Skills.get()+"\t"+Student_Age.get()+"\t"+Edu.get()+"\t"

    with open("Data.txt","a")as f1:
        f1.write(s)
        f1.close()



    # Validation
    if name == "" or email == "" or mobile == "" or password == "" or confirm_password == "":
        messagebox.showerror("Error!", "Please fill all information!")
    elif password != confirm_password:
        messagebox.showerror("Error!", "Passwords don't match!")
    elif gender.get() == "":
        messagebox.showerror("Error!", "Please select your gender!")
    else:
        messagebox.showinfo(
            "Success!",
            "Your registration is completed successfully!")
        

    print("Username:", name)
    print("Email:", email)
    print("Mobile Number:", mobile)
    print("Password:", Pass.get())
    print("Gender:", gender.get())
    print("Skills:", Skills)
    print(Edu.get())
    print(Student_Age.get())


# Variables
gender = StringVar(value="male")

p = IntVar()
sq = IntVar()
j = IntVar()
js = IntVar()

Edu=StringVar(value="None")
Student_Age=IntVar(value=18)
mobile=StringVar()


# Username
L1 = Label(root, text="Enter username:", font=("Times New Roman", 20))
L1.grid(row=1, column=0, padx=10, pady=10)
username = Entry(root, font=("Times New Roman", 20, "italic"))
username.grid(row=1, column=1, padx=10, pady=10)

# Email
L2 = Label(root, text="Enter Email:", font=("Times New Roman", 20))
L2.grid(row=2, column=0, padx=10, pady=10)
Email = Entry(root, font=("Times New Roman", 20, "italic"))
Email.grid(row=2, column=1, padx=10, pady=10)

# Mobile Number
L3 = Label(root, text="Enter Mobile number:", font=("Times New Roman", 20))
L3.grid(row=3, column=0, padx=10, pady=10)
Mobile_number = Entry(root, font=("Times New Roman", 20),textvariable=mobile)
Mobile_number.grid(row=3, column=1, padx=10, pady=10)

# Gender
L4 = Label(root, text="Select Gender!", font=("Times New Roman", 20))
L4.grid(row=5, column=0,columnspan=2, pady=10)
m = Radiobutton(root,text="Male",font=("Times New Roman", 17),variable=gender,value="Male")
m.grid(row=6, column=0)

f = Radiobutton(root,text="Female",font=("Times New Roman", 17),variable=gender,value="Female")
f.grid(row=6, column=1)

# Password
L5 = Label(root, text="Enter Password:", font=("Times New Roman", 20))
L5.grid(row=7, column=0, padx=10, pady=10)
Pass = Entry(root, font=("Times New Roman", 20), show="*")
Pass.grid(row=7, column=1, padx=10, pady=10)

# Verify Password
L6 = Label(root, text="Verify Password:", font=("Times New Roman", 20))
L6.grid(row=8, column=0, padx=10, pady=10)

verify_password = Entry(root, font=("Times New Roman", 20), show="*")
verify_password.grid(row=8, column=1, padx=10, pady=10)


# Skills
L7 = Label(root, text="Select Skills", font=("Times New Roman", 20))
L7.grid(row=9, column=0,columnspan=2,pady=10)

Checkbutton(root, text="Python",font=("Times New Roman", 15),variable=p).grid(row=10, column=0)
Checkbutton(root, text="SQL",font=("Times New Roman", 15),variable=sq).grid(row=10, column=1)
Checkbutton(root, text="Java",font=("Times New Roman", 15),variable=j).grid(row=11, column=0)
Checkbutton(root, text="Javascript",font=("Times New Roman", 15),variable=js).grid(row=11, column=1)

L8=Label(root, text="Select your Education !",font=("Times New Roman", 15),pady=10)
L8.grid(row=12,column=0,)

Education=ttk.Combobox(root,values=["None","SSC","HSC","BCA","MCA","BCS","MCS"],textvariable=Edu)
Education.grid(row=12,column=1)

L9=Label(root,text="Select your Age !",font=("Times New Roman", 15),pady=10)
L9.grid(row=14,column=0)

Age=Spinbox(root,from_=18,to=30,textvariable=Student_Age)
Age.grid(row=14,column=1)


B1 = Button(root,text="Submit",font=("Bell MT", 20, "bold"),bg="white",fg="green",command=submit_form)
B1.grid(row=16, column=0, pady=10)

B2 = Button(root,text="Exit",font=("Bell MT", 20, "bold"),bg="white",fg="red",command=root.destroy)
B2.grid(row=16, column=1, pady=10)


root.mainloop()
