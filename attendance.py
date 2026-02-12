from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import csv
import os
from tkinter import filedialog
mydata = []

import PIL

class Attendance:    
    def __init__(self,root):
        self.root = root
        self.root.geometry("1200x600")
        self.root.title("Student Attendance")

        title_lbl = Label(self.root, text="Student Attendance System ", font=("Arial", 20, "italic"), bg="white", fg="blue")
        title_lbl.place(x=0, y=0, width=1200, height=45)


        # variables
        self.var_atten_id = StringVar()
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_dep = StringVar()
        self.var_time = StringVar()
        self.var_date = StringVar()
        self.var_atten_status = StringVar()


        # 1st image
        img1 = Image.open(r"Images\studentDetails\student_01.jpg")
        img1 = img1.resize((600, 100), PIL.Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        f_lbl1 = Label(self.root, image=self.photoimg1)
        f_lbl1.place(x=0, y=47, width=600, height=100)

        # 2nd image
        img2 = Image.open(r"Images\studentDetails\student_02.jpg")
        img2 = img2.resize((600, 100), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        f_lbl2 = Label(self.root, image=self.photoimg2)
        f_lbl2.place(x=600, y=47, width=600, height=100)

        # background Image(Color)
        bg_img = Label(self.root, bg="darkred")
        bg_img.place(x=0, y=150, width=1200, height=600)

        # FRAME
        main_frame = Frame(bg_img, bd=2, bg="white")
        main_frame.place(x=20, y=10, width=1160, height=425)

        # Left label frame
        left_frame = LabelFrame(main_frame, text='Student Attendance Details', font=('times new roman', 12, "bold"), bg="white", fg='darkred', bd=2, relief=RIDGE)
        left_frame.place(x=10, y=10, width=570, height=400)

        # Attendance 
        Student_attendance = Label(left_frame, text="ID:", font=('times new roman', 12, 'bold'), bg='white')
        Student_attendance.grid(row=0, column=0, padx=10, sticky=W)

        Attendance_entry = ttk.Entry(left_frame, textvariable=self.var_atten_id,width=20)
        Attendance_entry.grid(row=0, column=1, padx=5, pady=10, sticky=W)

        # Roll
        Student_roll = Label(left_frame, text="Roll:", font=('times new roman', 12, 'bold'), bg='white')
        Student_roll.grid(row=0, column=2, padx=10, sticky=W)

        roll = ttk.Entry(left_frame, textvariable=self.var_roll,width=20)
        roll.grid(row=0, column=3, padx=5, pady=10, sticky=W)

        # Name
        StudentName = Label(left_frame, text="Name:", font=('times new roman', 12, 'bold'), bg='white')
        StudentName.grid(row=1, column=0, padx=10, sticky=W)

        name_entry = ttk.Entry(left_frame, textvariable=self.var_name,width=20)
        name_entry.grid(row=1, column=1, padx=5, pady=10, sticky=W)

        # Department
        St_department = Label(left_frame, text="Department:", font=('times new roman', 12, 'bold'), bg='white')
        St_department.grid(row=1, column=2, padx=10, sticky=W)

        St_department = ttk.Entry(left_frame, textvariable=self.var_dep ,width=20)
        St_department.grid(row=1, column=3, padx=5, pady=10, sticky=W)

        # Time
        St_time = Label(left_frame, text="Time:", font=('times new roman', 12, 'bold'), bg='white')
        St_time.grid(row=2, column=0, padx=10, sticky=W)

        time_entry = ttk.Entry(left_frame, textvariable=self.var_time,width=20)
        time_entry.grid(row=2, column=1, padx=5, pady=10, sticky=W)

        # Date
        St_date = Label(left_frame, text="Date:", font=('times new roman', 12, 'bold'), bg='white')
        St_date.grid(row=2, column=2, padx=10, sticky=W)

        St_date_entry = ttk.Entry(left_frame, textvariable=self.var_date ,width=20)
        St_date_entry.grid(row=2, column=3, padx=5, pady=10, sticky=W)

        # Attendance Status
        student_status = Label(left_frame, text="Attendance Status", font=('times new roman', 12, 'bold'), bg='white')
        student_status.grid(row=3, column=0, padx=10, sticky=W)

        status_combo = ttk.Combobox(left_frame,textvariable=self.var_atten_status ,font=('times new roman', 12, 'bold'), state='readonly', width=16)
        status_combo['values'] = ('Status', 'Present', 'Absent')
        status_combo.current(0)
        status_combo.grid(row=3, column=1, pady=7, sticky=W)

        # Button Frame
        btn_frame=Frame(left_frame, bd=2, relief=RIDGE, bg='white')
        btn_frame.place(x=0, y=348, width=565, height=30)

        # import buttons
        import_btn = Button(btn_frame, text="Import csv", command=self.importCsv, width=19, font=('times new roman', 10, 'bold'), bg='blue', fg='white')
        import_btn.grid(row=0, column=0)

        # export button
        export_btn = Button(btn_frame, text="Export csv",command=self.exportCsv ,width=19, font=('times new roman', 10, 'bold'), bg='blue', fg='white')
        export_btn.grid(row=0, column=1)

        # delete button
        update_btn = Button(btn_frame, text="Update", width=19, font=('times new roman', 10, 'bold'), bg='blue', fg='white')
        update_btn.grid(row=0, column=2)

        # reset button
        reset_btn = Button(btn_frame, command=self.reset_data,text="Reset", width=19, font=('times new roman', 10, 'bold'), bg='blue', fg='white')
        reset_btn.grid(row=0, column=3)

        # Right label frame
        right_frame = LabelFrame(main_frame, text='Student Details',  font=('times new roman', 12, "bold"), bg="white", fg='darkred', bd=2, relief=RIDGE)
        right_frame.place(x=600, y=10, width=545, height=400)

        # Table Frame
        table_frame = LabelFrame(right_frame, bd=2, bg='white', relief=RIDGE)
        table_frame.place(x=10, y=10, width=520, height=350)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.student_table = ttk.Treeview(table_frame, columns=('id', 'roll', 'name', 'dep', 'time', 'date', 'status'), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading('id', text='Attendance ID')
        self.student_table.heading('roll', text='Roll No')
        self.student_table.heading('name', text='Name')
        self.student_table.heading('dep', text='Department')
        self.student_table.heading('time', text='Time')
        self.student_table.heading('date', text='Date')
        self.student_table.heading('status', text='Status')
        self.student_table['show'] = 'headings'

        self.student_table.column('id', width=100)
        self.student_table.column('roll', width=100)
        self.student_table.column('name', width=100)
        self.student_table.column('dep', width=100)
        self.student_table.column('time', width=100)
        self.student_table.column('date', width=100)
        self.student_table.column('status', width=100)

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)

    # Fetch data
    def fetchData(self, rows):
        self.student_table.delete(*self.student_table.get_children())
        for i in rows:
            self.student_table.insert('', END, values=i)
        
    # Import CSV
    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("All File", "*.*")), parent=self.root)
        with open(fln) as myfile:
            csvread = csv.reader(myfile, delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)

    # export CSV
    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No data found to export", parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("All File", "*.*")), parent=self.root)
            with open(fln, mode='w', newline='') as myfile:
                exp_write = csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export", "Your data exported to " + os.path.basename(fln) + " successfully")
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    # get cursor
    def get_cursor(self, event=""):
        cursor_row = self.student_table.focus()
        content = self.student_table.item(cursor_row)
        rows = content['values']

        self.var_atten_id.set(rows[0])
        self.var_roll.set(rows[1])
        self.var_name.set(rows[2])
        self.var_dep.set(rows[3])
        self.var_time.set(rows[4])
        self.var_date.set(rows[5])
        self.var_atten_status.set(rows[6])

    # reset
    def reset_data(self):
        self.var_atten_id.set("")
        self.var_roll.set("")
        self.var_name.set("")
        self.var_dep.set("")
        self.var_time.set("")
        self.var_date.set("")
        self.var_atten_status.set("")


        



















if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
