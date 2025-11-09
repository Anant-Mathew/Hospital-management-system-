# importing all the modules
from tkinter import *
from tkinter import messagebox
import pickle
from datetime import datetime
import os
import tempfile

# getting the date from the system
Date = datetime.today().strftime('%d-%m-%y')

# making the doctor list
Doctor_Names = []
doctor_sallary = []
s = " "
with open("doctor_list_file.dat", "rb") as doctor_list_file:
    try:
        while s:
            s = pickle.load(doctor_list_file)
            Doctor_Names.append(s[0])
            doctor_sallary.append(s[2])
    except:
        pass


# defining all the functions needed in the program


# defining the opd registration
def registration_tab():
    # defining the opd next button
    def opd_next_key():

        with open("OPD_file_Records.dat", "ab") as file_Records:
            details = [Patient_name.get(), opd_Registration_number.get(), Date, Age.get(), gender_value_inside.get(),
                       Address.get(), Phone_No.get(), by_value_inside.get(), to_value_inside.get()]
            Name = details[0]
            Registration_number = details[1]
            date = Date
            age = details[3]
            sex = details[4]
            phone_No = details[5]
            address = details[6]
            Reffered_to = details[7]
            if details[7] == "NONE":
                amount = "NONE"
            else:
                amount = doctor_sallary[Doctor_Names.index(Reffered_to)]
            pickle.dump(details, file_Records)
            opd_Registration_number.delete(0, END)
            opd_Registration_number.insert(0, int(Registration_number) + 1)
            Patient_name.delete(0, END)
            Age.delete(0, END)
            Address.delete(0, END)
            Phone_No.delete(0, END)
        if var.get() == 1:
            bill = f"Hospital Name \nHospital address\n\
-------------------------------------------------------------------------------- \n\
Name : {Name}      Registration number : {Registration_number}\n\
Date : {date}    Age : {age}    Gender : {sex}    Phone no. : {phone_No}\n\
Address : {address}  Reffered to : {Reffered_to}  \n\
------------------------------------------------------------------------------- \n\
                              Bill / Receipts\n\
Sr. no.       Particulars                                       Amount\n\
  01         Consultancy                                        {amount}        \n\
-------------------------------------------------------------------------------- \n\
                                                   Total billed {amount}"
            temperaryfile = tempfile.mkdtemp()
            k = open((temperaryfile + ".txt"), "w")
            k.write(bill)
            os.startfile((temperaryfile + ".txt"), "print")


    global details
    with open("OPD_file_Records.dat", "rb") as OPD_file_Records:
        c = 0
        opd_list = []
        try:
            while TRUE:
                opd_data = pickle.load(OPD_file_Records)
                c = c + 1
                opd_list.append(opd_data)
        except:
            if c > 1:
                opd_registration_number = len(opd_list) + 1
            else:
                opd_registration_number = 1

        OPD_registration_window = Toplevel()
        opd_frame = Frame(OPD_registration_window)
        OPD_registration_window.maxsize(height=370, width=741)
        background = PhotoImage(file="registration_background10.png")
        # creating widgets
        background_lable = Label(opd_frame, image=background)
        opd_Registration_number_lable = Label(opd_frame, text="OPD Registration number", font=("Agency FB", 18))
        opd_Registration_number = Entry(opd_frame, font=("Agency FB", 18))
        opd_Registration_number.insert(index=0, string=opd_registration_number)
        Patient_name_lable = Label(opd_frame, text="Patient name", font=("Agency FB", 18))
        Patient_name = Entry(opd_frame, font=("Agency FB", 18))
        Age_lable = Label(opd_frame, text="Age", font=("Agency FB", 18))
        Age = Entry(opd_frame, font=("Agency FB", 18))
        gender_value_inside = StringVar(opd_frame)
        gender_value_inside.set("NONE")
        Gender_lable = Label(opd_frame, text="Gender", font=("Agency FB", 18))
        Gender = OptionMenu(opd_frame, gender_value_inside, *["Male", "Female"])
        Address_lable = Label(opd_frame, text="Address", font=("Agency FB", 18))
        Address = Entry(opd_frame, font=("Agency FB", 18))
        Phone_No_lable = Label(opd_frame, text="Phone No.", font=("Agency FB", 18))
        Phone_No = Entry(opd_frame, font=("Agency FB", 18))
        reffered_by_lable = Label(opd_frame, text="Reffered By", font=("Agency FB", 18))
        by_value_inside = StringVar(opd_frame)
        by_value_inside.set("NONE")
        reffered_by = OptionMenu(opd_frame, by_value_inside, *Doctor_Names)
        reffered_to_lable = Label(opd_frame, text="Reffered To", font=("Agency FB", 18))
        to_value_inside = StringVar(opd_frame)
        to_value_inside.set("NONE")
        reffered_to = OptionMenu(opd_frame, to_value_inside, *Doctor_Names)
        var = IntVar()
        to_print = Checkbutton(opd_frame, text="Print", variable=var)
        opd_entery_button = Button(opd_frame, text="proceed", font=("Agency FB", 18), command=opd_next_key)
        # packing all the widgets
        background_lable.grid(row=1, column=1, columnspan=30, rowspan=12)
        opd_Registration_number_lable.grid(row=1, column=1)
        opd_Registration_number.grid(row=1, column=2)
        Patient_name_lable.grid(row=1, column=3)
        Patient_name.grid(row=1, column=4)
        Age_lable.grid(row=3, column=1)
        Age.grid(row=3, column=2)
        Gender_lable.grid(row=3, column=3)
        Gender.grid(row=3, column=4)
        Address_lable.grid(row=4, column=1)
        Address.grid(row=4, column=2)
        Phone_No_lable.grid(row=4, column=3)
        Phone_No.grid(row=4, column=4)
        reffered_by_lable.grid(row=5, column=1)
        reffered_by.grid(row=5, column=2)
        reffered_to_lable.grid(row=5, column=3)
        reffered_to.grid(row=5, column=4)
        to_print.grid(row=6, column=2)
        opd_entery_button.grid(row=6, column=4)
        opd_frame.pack()
        OPD_registration_window.mainloop()
    # defining search patient menu


def search_patient():
    # defining search patient button
    def search_button():
        global seacrh_out_frame
        try:
            seacrh_out_frame.destroy()
        except:
            pass
        seacrh_out_frame = Frame(search_patient_window)
        New_background = PhotoImage(file="background image2.png")
        background_lable = Label(seacrh_out_frame, image=New_background)
        background_lable.grid(row=1, column=1, columnspan=30, rowspan=12)

        with open("OPD_file_Records.dat", "rb") as OPD_file_Records:
            structure = ["Patient_name", "opd_Registration_number", "Date", "Age", "Gender", "Address", "Phone_No",
                         "Reffered_by", "Reffered_to"]
            to_find = search_box_entry.get()
            field = structure.index(value_inside.get())
            try:
                s = " "
                r = 0
                while s:
                    c = 0
                    s = pickle.load(OPD_file_Records)
                    if to_find in s[field] or r == 0:
                        r += 1
                        for values in s:
                            c += 1
                            value = Label(seacrh_out_frame, text=values, font=("Agency FB", 18))
                            value.grid(row=r, column=c)
            except:
                if r == 1:
                    value = Label(seacrh_out_frame, text="The record was not found", font=("Agency FB", 22), fg="red")
                    value.grid(row=2, column=1)
            seacrh_out_frame.pack(side=BOTTOM, expand=TRUE, fill=BOTH)
            # the search

    search_patient_window = Toplevel()
    search_patient_window.minsize(width=500, height=600)
    # Creating Widgets
    seacrh_pannel_frame = Frame(search_patient_window)
    options_entry = ["Patient_name", "opd_Registration_number", "Date", "Age", "Gender", "Address", "Phone_No",
                     "Reffered_by", "Reffered_to"]
    value_inside = StringVar(search_patient_window)
    value_inside.set("opd_Registration_number")
    search_box_options = OptionMenu(seacrh_pannel_frame, value_inside, *options_entry)
    search_box_options.grid(row=1, column=1)
    search_box_entry = Entry(seacrh_pannel_frame, font=("Agency FB", 18))
    search_box_enter = Button(seacrh_pannel_frame, font=("Agency FB", 18), text="Search", command=search_button)
    # packing widegts
    search_box_entry.grid(row=1, column=2)
    search_box_enter.grid(row=1, column=3)
    seacrh_pannel_frame.pack(side=TOP, expand=TRUE, fill=BOTH)

    search_patient_window.mainloop()


# defning the Add user menu
def Add_User():
    # defining the enter button of the add new window
    def Addnew_enter_passwd():
        if (new_passwd.get()) == (confirm_passwd.get()) or (new_passwd.get()) == " " or (confirm_passwd.get()) == " ":
            with open("User_info.dat", "ab") as key_file:
                pickle.dump({New_Username_entry.get(): confirm_passwd.get()}, key_file)
            messagebox.showinfo(title="Information", message="The user is added !")
            Add_User.destroy()
        else:
            messagebox.showwarning(title="Error", message="Check  password again .")

    if User == "Admin":
        Add_User = Toplevel()
        Add_User.title("HMS")
        Add_User.maxsize(width=650, height=700)
        # creating all the widegts 
        Newuser_background = PhotoImage(file="background1 - Copy.png")
        Newuser_background_lable = Label(Add_User, image=Newuser_background)
        New_Username_lable = Label(Add_User, font=("Agency FB", 18), text="User Name")
        New_Username_entry = Entry(Add_User, font=("Agency FB", 18))
        new_passwd_lable = Label(Add_User, text="Password", font=("Agency FB", 18))
        new_passwd = Entry(Add_User, font=("Agency FB", 18), show="*")
        confirm_passwd_lable = Label(Add_User, text="Confirm Password", font=("Agency FB", 18))
        confirm_passwd = Entry(Add_User, font=("Agency FB", 18), show="*")
        Addnew_enterbutton = Button(Add_User, text="Enter", command=Addnew_enter_passwd, font=("Agency FB", 18))
        # packing all the widgets
        Newuser_background_lable.grid(row=1, column=1, columnspan=30, rowspan=12)
        New_Username_lable.grid(row=4, column=15)
        New_Username_entry.grid(row=4, column=16)
        new_passwd_lable.grid(row=5, column=15)
        new_passwd.grid(row=5, column=16)
        confirm_passwd_lable.grid(row=6, column=15)
        confirm_passwd.grid(row=6, column=16)
        Addnew_enterbutton.grid(row=7, column=16)

        Add_User.mainloop()
    else:
        messagebox.showinfo(title="Attention!", message="Only Admin can add new users .")


def Add_doctor():
    # defining the enter button of the add new window
    def Addnew_doctor():
        with open("doctor_list_file.dat", "ab") as key_file:
            pickle.dump(
                [Add_doctorname_entry.get(), Add_doctorfield.get(), Add_doctorfees.get(), Add_doctorphone.get()],
                key_file)
            messagebox.showinfo(title="Information", message="The doctor is added !")
            Add_doctor.destroy()

    if User == "Admin":
        Add_doctor = Toplevel()
        Add_doctor.title("HMS")
        Add_doctor.maxsize(width=650, height=700)
        # creating all the widegts 
        Add_doctor_background = PhotoImage(file="background1 - Copy.png")
        Add_doctor_background_lable = Label(Add_doctor, image=Add_doctor_background)
        Add_doctorname_lable = Label(Add_doctor, font=("Agency FB", 18), text="Name")
        Add_doctorname_entry = Entry(Add_doctor, font=("Agency FB", 18))
        Add_doctorfield_lable = Label(Add_doctor, text="Speciliation", font=("Agency FB", 18))
        Add_doctorfield = Entry(Add_doctor, font=("Agency FB", 18))
        Add_doctorfees_lable = Label(Add_doctor, text="fees", font=("Agency FB", 18))
        Add_doctorfees = Entry(Add_doctor, font=("Agency FB", 18))
        Add_doctorphone_lable = Label(Add_doctor, text="Phone No. ", font=("Agency FB", 18))
        Add_doctorphone = Entry(Add_doctor, font=("Agency FB", 18))
        Addnew_enterbutton = Button(Add_doctor, text="Enter", command=Addnew_doctor, font=("Agency FB", 18))
        # packing all the widgets
        Add_doctor_background_lable.grid(row=1, column=1, columnspan=30, rowspan=12)
        Add_doctorname_lable.grid(row=4, column=15)
        Add_doctorname_entry.grid(row=4, column=16)
        Add_doctorfield_lable.grid(row=5, column=15)
        Add_doctorfield.grid(row=5, column=16)
        Add_doctorfees_lable.grid(row=6, column=15)
        Add_doctorfees.grid(row=6, column=16)
        Add_doctorphone_lable.grid(row=7, column=15)
        Add_doctorphone.grid(row=7, column=16)
        Addnew_enterbutton.grid(row=8, column=16)

        Add_doctor.mainloop()
    else:
        messagebox.showinfo(title="Attention!", message="Only Admin can add new doctors .")


# creating the main window 
def main_window():
    main_window = Tk()
    main_window.title("Hospital Management System")
    main_window.config(bg="black")
    main_window.minsize(width=700, height=500)
    main_window.maxsize(width=700, height=500)
    # creating widgets
    window_frame = Frame(main_window)
    background_main = PhotoImage(file="background2.png")
    background_lable_main = Label(window_frame, image=background_main)
    Registration_button = Button(window_frame, font=("Agency FB", 18), text="Registrations", command=registration_tab,
                                 padx=7, pady=7)
    search_button = Button(window_frame, font=("Agency FB", 18), text="Search", command=search_patient, padx=7, pady=7)
    # packing widgets
    background_lable_main.grid(row=1, column=1, columnspan=30, rowspan=12)
    Registration_button.grid(row=4, column=14)
    search_button.grid(row=6, column=14)
    window_frame.pack()
    # defining the menubar    
    main_menubar = Menu(main_window)
    main_window.config(menu=main_menubar)
    file_menu = Menu(main_menubar, tearoff=0)
    main_menubar.add_cascade(label="file", menu=file_menu)
    file_menu.add_command(label="Registration", command=registration_tab)
    file_menu.add_command(label="Search Patient", command=search_patient)
    file_menu.add_command(label="exit", command=main_window.quit)
    edit_menu = Menu(main_menubar, tearoff=0)
    main_menubar.add_cascade(label="edit", menu=edit_menu)
    edit_menu.add_command(label="Add User", command=Add_User)
    edit_menu.add_command(label="Add Doctor", command=Add_doctor)

    main_window.attributes('-topmost', 1)
    main_window.attributes('-topmost', 0)

    main_window.mainloop()


# Creating the login window
# defining the login window enter key
def enter_passwd():
    global User
    c = 0
    User = Username.get()
    with open("User_info.dat", "rb") as key_file:
        try:
            while True:
                key = pickle.load(key_file)
                if User in key.keys():
                    c += 1
                    if (passwd.get()) == key[Username.get()]:
                        login_window.destroy()
                        main_window()
                        break
                    else:
                        messagebox.showwarning(title="Error",
                                               message="Invalid password ")

        except:
            if c == 0:
                messagebox.showwarning(title="Error",
                                       message="The Username does not exist.")


login_window = Tk()
login_window.title("Hospitel Management System")
window_icon = PhotoImage(file="HMSlogo.png")
login_window.iconphoto(True, window_icon)
login_window.config(bg="black")
login_window.minsize(width=700, height=500)
login_window.maxsize(width=700, height=500)
# the wigits of the passwd screen
login_frame = Frame(login_window, bg="black")
background = PhotoImage(file="background2.png")
background_lable = Label(login_frame, image=background)
background_lable.grid(row=1, column=1, columnspan=30, rowspan=12)
Username_lable = Label(login_frame,
                       text="Username",
                       font=("Agency FB", 18))
Username_lable.grid(row=5, column=15)
Username = Entry(login_frame,
                 font=("Agency FB", 18))
Username.grid(row=5, column=16)
passwd_lable = Label(login_frame,
                     text="Passward",
                     font=("Agency FB", 18))
passwd_lable.grid(row=6, column=15)
passwd = Entry(login_frame,
               font=("Agency FB", 18),
               show="*")
passwd.grid(row=6, column=16)
enterbutton = Button(login_frame,
                     text="Enter",
                     command=enter_passwd,
                     font=("Agency FB", 18),
                     activeforeground="black",
                     activebackground="red")
enterbutton.grid(row=7, column=16)
login_frame.pack(expand=1)
login_window.mainloop()
