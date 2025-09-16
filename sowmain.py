from tkinter import*
from tkinter import messagebox
from tkinter import ttk
from datetime import datetime
# import tkinter as tk
# from PIL import Image,ImageTk
student_database = {
    "556":"svecw123",
    "509":"svecw123",
    "560":"123",
    "530":"svecw123"
}
faculty_database={
    "abc":"123"
}
root=Tk()
class Home:
    def ___init___(self,root):
        self.root=root
        self.root.title("Permission catalog")
        self.heading_label=Label(root,text="welcome to application",font=("Times New Roman",30,"bold"))
        self.heading_label.pack(pady=(10,0),fill='x')
        self.btn_student=Button(root,text="Student",fg="blue",width=15,height=2,font=("Times New Roman",15),command = lambda user_type="student":self.open_login(user_type))
        self.btn_student.place(x=200,y=150)
        self.btn_faculty=Button(root,text="Faculty",fg="blue",width=15,height=2,font=("Times New Roman",15),command= lambda user_type="faculty":self.open_login(user_type))
        self.btn_faculty.place(x=200,y=250)
        self.message_label = Label(root, text="", font=("courier new", 14, "bold"), fg="red")
        self.message_label.pack()

    def open_login(self,user_type):
        self.heading_label.destroy()
        self.btn_student.destroy()
        self.btn_faculty.destroy()
        self.root.title("LOGIN CREDENTIALS")
        self.login_ID=Label(root,text=f"{user_type}-ID",font=("courier new",14,"bold"))
        self.login_ID.place(x=80,y=90)
        self.password=Label(root,text="Password",font=("courier new",14,"bold"))
        self.password.place(x=100,y=160)
        self.entry_id=Entry(root)
        self.entry_id.place(x=200,y=80,width=250,height=50)
        self.entry_passwd=Entry(root,show='*')
        self.entry_passwd.place(x=200,y=150,width=250,height=50)
        self.submit=Button(root,text="Submit",font=("bold"),command=lambda user_type=user_type:self.login(user_type))
        self.submit.place(x=380,y=280)
        self.back=Button(root,text="Back",font=("bold"),command=self.select_back)
        self.back.place(x=200,y=280)

    def select_back(self):
        self.heading_label.destroy()
        self.btn_student.destroy()
        self.btn_faculty.destroy()
        self.message_label.destroy()
        self.entry_id.destroy()
        self.entry_passwd.destroy()
        self.login_ID.destroy()
        self.password.destroy()
        self.submit.destroy()
        self.back.destroy()
        #self.message_label.config(text="")
        home = Home(root)
    
    def login(self,user_type):
        username=self.entry_id.get()
        password=self.entry_passwd.get()
        username=username.lower()
        if user_type == "student" and username in student_database and student_database[username]==password:
            #messagebox.showinfo("Login Successful!!")
            self.message_label.config(text="Student login successful", fg="green")
            self.entry_id.delete(0, END)
            self.entry_passwd.delete(0, END)
            self.show_next_form("student")
        elif user_type == "faculty" and username in faculty_database and faculty_database[username]==password:
            #messagebox.showinfo("Login successful!!")
            self.message_label.config(text="Faculty login successful", fg="green")
            self.entry_id.delete(0, END)
            self.entry_passwd.delete(0, END)
            self.show_next_form("faculty")
        else:
            #messagebox.showinfo("Invalid Login Credentials!!")
            self.message_label.config(text="Invalid Login Credentials", fg="red")
            self.entry_id.delete(0, END)
            self.entry_passwd.delete(0, END)
        
    def show_next_form(self,user_type):
        self.login_ID.destroy()
        self.password.destroy()
        self.submit.destroy()
        #self.back.destroy()
        # self.back1=Button(root,text="Back",font=("bold"),command=self.select_back1)
        # self.back1.place(x=80,y=350)
        self.entry_id.destroy()
        self.entry_passwd.destroy()
        self.message_label.config(text="")
        if user_type=="student":
            self.heading_label=Label(root,text="Student Forum",font=("Times New Roman",20,"bold"))
            self.heading_label.place(x=210,y=30)
            self.label1=Button(root,text="Request",fg="blue",width=15,height=2,font=("courier new",16,"bold"))
            self.label1.place(x=200,y=90)
        elif user_type=="faculty":
            self.heading_label=Label(root,text="Faculty Forum",font=("Times New Roman",20,"bold"))
            self.heading_label.place(x=210,y=30)
            self.label1=Button(root,text="Students Requests",fg="blue",width=18,height=2,font=("courier new",16,"bold"))
            self.label1.place(x=200,y=90)
            self.upcoming_events=Button(root,text="Add Events",fg="blue",width=15,height=2,font=("courier new",16,"bold"),command=lambda user_type=user_type:self.add_event())
            self.upcoming_events.place(x=200,y=270)
        self.todays_event=Button(root,text="Today's events",fg="blue",width=15,height=2,font=("courier new",16,"bold"))
        self.todays_event.place(x=200,y=180)
        self.back1=Button(root,text="Back",font=("bold"),command=self.select_back1)
        self.back1.place(x=80,y=350)
    
    
    

    def add_event(self):
        self.heading_label.destroy()
        self.todays_event.destroy()
        self.upcoming_events.destroy()
        self.label1.destroy()
        self.back.destroy()
        self.root.title("Adding the events")
        self.event_label=Label(root,text=f"Event name",font=("courier new",14,"bold"))
        self.event_label.place(x=80,y=90)
        self.venue_label=Label(root,text="venue",font=("courier new",14,"bold"))
        self.venue_label.place(x=100,y=160)
        self.entry_event=Entry(root)
        self.entry_event.place(x=200,y=80,width=250,height=50)
        self.entry_venue=Entry(root)
        self.entry_venue.place(x=200,y=150,width=250,height=50)
        current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.date_label = Label(root, text="Event date", font=("courier new", 14,"bold"))
        self.date_label.place(x=80, y=220)
        self.entry_date=Entry(root)
        self.entry_date.place(x=200,y=210,width=250,height=50)
        venue_info=self.entry_venue.get()
        event_info=self.entry_event.get()
        date_info=self.entry_date.get()



    def select_back1(self):
        self.back1.destroy()
        self.heading_label.destroy()
        self.todays_event.destroy()
        self.upcoming_events.destroy()
        self.label1.destroy()
        self.entry_id.destroy()
        self.entry_passwd.destroy()
        self.login_ID.destroy()
        self.password.destroy()
        self.submit.destroy()
        self.back.destroy()
        # self.tree.destroy()
        self.message_label.config(text="")
        self.event_label.destroy()
        self.venue_label.destroy()
        self.date_label.destroy()
        self.entry_event.destroy()
        self.entry_venue.destroy()
        self.entry_date.destroy()
        home = Home(root)
    


home=Home(root)
root.geometry('600x400')
root.mainloop()