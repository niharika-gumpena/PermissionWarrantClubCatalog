from tkinter import*
from tkinter import messagebox
from datetime import datetime
#from PIL import Image,ImageTk
student_database = {
    "556":"svecw123",
    "22b01a0509":"svecw123",
    "22b01a0560":"svecw123",
    "22b01a0530":"svecw123"
}
faculty_database={
    "abc":"svecw123",
    "faculty1":"svecw123"
}

events_data = {
    "Event 1": {
        "Date": "2024-01-10",
        "Faculty": "John Doe",
        "Details": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. ...",
    },
    "Event 2": {
        "Date": "2024-01-10",
        "Faculty": "Jane Smith",
        "Details": "Another event details go here...",
    },
    "Event 3": {
        "Date": "2024-01-10",
        "Faculty": "Bob Johnson",
        "Details": "More event details...",
    },
}
root=Tk()
class Home:
    def __init__(self,root):
        self.root=root
        self.root.title("Permission catalog")
        '''self.bg_img=Image.open("bg.png")
        self.bg_img=self.bg_img.resize((600,400))
        self.bg_img=ImageTk.PhotoImage(self.bg_img)
        self.bg_lbl=Label(root,image=self.bg_img)
        self.bg_lbl.place(x=0, y=0)
        self.create_home_screen()'''

    #def create_home_screen(self):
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
        self.e1=Entry(root)
        self.e1.place(x=200,y=80,width=250,height=50)
        self.e2=Entry(root)
        self.e2.place(x=200,y=150,width=250,height=50)
        self.submit=Button(root,text="Submit",font=("bold"),command=lambda user_type=user_type:self.login(user_type))
        self.submit.place(x=380,y=280)
        self.back=Button(root,text="Back",font=("bold"),command=self.select_back)
        self.back.place(x=200,y=280)

    def select_back(self):
        self.heading_label.destroy()
        self.btn_student.destroy()
        self.btn_faculty.destroy()
        self.message_label.destroy()
        self.e1.destroy()
        self.e2.destroy()
        self.login_ID.destroy()
        self.password.destroy()
        self.submit.destroy()
        self.back.destroy()
        #self.message_label.config(text="")
        home = Home(root)
    
    def login(self,user_type):
        username=self.e1.get()
        password=self.e2.get()
        username=username.lower()
        if user_type == "student" and username in student_database and student_database[username]==password:
            #messagebox.showinfo("Login Successful!!")
            self.message_label.config(text="Student login successful", fg="green")
            self.e1.delete(0, END)
            self.e2.delete(0, END)
            self.show_next_form("student")
        elif user_type == "faculty" and username in faculty_database and faculty_database[username]==password:
            #messagebox.showinfo("Login successful!!")
            self.message_label.config(text="Faculty login successful", fg="green")
            self.e1.delete(0, END)
            self.e2.delete(0, END)
            self.show_next_form("faculty")
        else:
            #messagebox.showinfo("Invalid Login Credentials!!")
            self.message_label.config(text="Invalid Login Credentials", fg="red")
            self.e1.delete(0, END)
            self.e2.delete(0, END)
        
    def show_next_form(self,user_type):
        self.login_ID.destroy()
        self.password.destroy()
        self.submit.destroy()
        self.back.destroy()
        self.back1=Button(root,text="Back",font=("bold"),command=self.select_back1)
        self.back1.place(x=80,y=350)
        self.e1.destroy()
        self.e2.destroy()
        self.message_label.config(text="")
        if user_type=="student":
            self.heading_label=Label(root,text="Student Forum",font=("Times New Roman",20,"bold"))
            self.heading_label.place(x=210,y=30)
            self.label1=Button(root,text="permissions",fg="blue",width=15,height=2,font=("courier new",16,"bold"))
            self.label1.place(x=200,y=90)
        elif user_type=="faculty":
            self.heading_label=Label(root,text="Faculty Forum",font=("Times New Roman",20,"bold"))
            self.heading_label.place(x=210,y=30)
            self.label1=Button(root,text="permissions",fg="blue",width=15,height=2,font=("courier new",16,"bold"))
            self.label1.place(x=200,y=100)
            self.upcoming_events=Button(root,text="Add Events",fg="blue",width=15,height=2,font=("courier new",16,"bold"),command=lambda user_type=user_type:self.add_event())
            self.upcoming_events.place(x=200,y=260)
        self.todays_event=Button(root,text="Today's events",fg="blue",width=15,height=2,font=("courier new",16,"bold"),command=lambda user_type=user_type:self.todays_events(user_type))
        self.todays_event.place(x=200,y=180)
        
    
    def add_event(self):
        self.heading_label.destroy()
        self.todays_event.destroy()
        self.upcoming_events.destroy()
        self.label1.destroy()
        self.back.destroy()
        self.back1.destroy()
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
        self.date_label.place(x=80, y=240)
        self.entry_date=Entry(root)
        self.entry_date.place(x=200,y=230,width=250,height=50)
        venue_info=self.entry_venue.get()
        event_info=self.entry_event.get()
        date_info=self.entry_date.get()
        self.back1=Button(root,text="Back",font=("bold"),command=self.select_back1)
        self.back1.place(x=80,y=350)
        self.submit_event = Button(root, text="Submit", font=("bold"), command=self.submit_event)
        self.submit_event.place(x=380, y=350)
        '''self.back=Button(root,text="Back",font=("bold"),command=lambda user_type=user_type:self.select_back_todays())
        self.back.place(x=200,y=280)'''

    def submit_event(self):
        
        venue_info = self.entry_venue.get()
        event_info = self.entry_event.get()
        date_info = self.entry_date.get()
        self.event_label.destroy()
        self.todays_event.destroy()
        self.entry_event.destroy()
        self.date_label.destroy()
        self.entry_date.destroy()
        self.entry_venue.destroy()
        self.venue_label.destroy()
        self.submit_event.destroy()
        #self.back1.destroy()
        self.back1=Button(root,text="Back",font=("bold"),command=self.select_back1)
        self.back1.place(x=80,y=350)
        print(f"Event: {event_info}, Venue: {venue_info}, Date: {date_info}")
        self.show_next_form("faculty")


    def todays_events(self,user_type):
        self.event_label.destroy()
        self.venue_label.destroy()
        self.todays_event.destroy()
        #self.upcoming_events.destroy()
        self.back.destroy()
        #self.back1.destroy()
        self.backtodays=Button(root,text="Back",font=("bold"),command=lambda user_type=user_type:self.select_back_todays())
        self.backtodays.place(x=200,y=400)
        '''self.backtodays=Button(root,text="Back",font=("bold"),command=lambda user_type=user_type:self.select_back_todays())
        self.backtodays.place(x=200,y=350)'''

        row = 40
        for event_name, event_info in events_data.items():
            event_box = Text(root, wrap=WORD, width=30, height=5, font=("courier new", 14), borderwidth=2, relief="solid", padx=10, pady=10)
            event_box.insert(INSERT, f"{event_name}\n")
            for key, value in event_info.items():
                event_box.insert(INSERT, f"{key}: {value}\n")
            event_box.place(x=80, y=row)

            row += 100

    def select_back_todays(self):
        self.backtodays.destroy()
        self.heading_label=Label(root, text="Student Forum" if "student" in user_type.lower() else "Faculty Forum", font=("Times New Roman", 20, "bold"))
        self.heading_label.place(x=210, y=30)
        self.label1=Button(root, text="permissions", fg="blue", width=15, height=2, font=("courier new", 16, "bold"))
        self.label1.place(x=200, y=90)
        self.todays_event=Button(root, text="Today's events", fg="blue", width=15, height=2, font=("courier new", 16, "bold"), command=lambda user_type=user_type: self.todays_events(user_type))
        self.todays_event.place(x=200, y=180)
        '''self.upcoming_events=Button(root, text="Upcoming Events", fg="blue", width=15, height=2, font=("courier new", 16, "bold"))
        self.upcoming_events.place(x=200, y=270)'''


    def select_back1(self):
        self.back1.destroy()
        x=self.heading_label.cget("text").lower() 
        self.heading_label.destroy()
        self.todays_event.destroy()
        self.upcoming_events.destroy()
        #self.upcoming_events.destroy()
        self.label1.destroy()
        self.e1.destroy()
        self.e2.destroy()
        #self.login_ID.destroy()
        #self.password.destroy()
        #self.submit.destroy()
        self.back.destroy()
        #self.message_label.config(text="")
        #home = Home(root)
        self.open_login("student" if "student" in x else "faculty")
        


home=Home(root)
root.geometry('600x400')
root.mainloop()