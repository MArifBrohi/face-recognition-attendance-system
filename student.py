from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2

import PIL

class Student:    
    def __init__(self,root):
        self.root = root
        self.root.geometry("1200x600")
        self.root.title("Student Details")


        # ======== variable ============

        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_sem = StringVar()
        self.var_id = StringVar()
        self.var_name = StringVar()
        self.var_email = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_add = StringVar()




        title_lbl = Label(self.root, text = "STUDENT MANAGEMENT ", font= ("Courier New", 25,"bold"), bg="gray", fg="blue")
        title_lbl.place(x=0, y=0, width=1200, height=45)

        # 1st image

        img1 = Image.open(r"Images\studentDetails\student_01.jpg")

        # ANTIALIAS was removed in Pillow 10.0.0 (after being deprecated through many previous versions). 
        # Now you need to use PIL.Image.LANCZOS or PIL.Image.Resampling.LANCZOS.

        # (This is the exact same algorithm that ANTIALIAS referred to, you just can no longer access it through the name ANTIALIAS.)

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

        bg_img = Label(self.root, bg="darkblue")
        bg_img.place(x=0, y=150, width=1200, height=600)

        # FRAME
        main_frame = Frame(bg_img,bd=2,bg="white")
        main_frame.place(x = 20,y=10,width = 1160,height=425)


        # Left label frame
        left_frame = LabelFrame(main_frame,text='Student Details', font=('times new roman',12,"bold"),bg="white",fg='darkred', bd=2, relief=RIDGE)
        left_frame.place(x=10, y=10, width=570, height=400)

        # current course information
        current_course_frame = LabelFrame(left_frame,text='Current Course Information', font=('times new roman',10,"bold"),bg="white", fg='darkred', bd=2, relief=RIDGE)
        current_course_frame.place(x=10, y=5, width=545, height=110)

        # Department
        dep_label = Label(current_course_frame,text="Department",font=('times new roman',10,'bold'),bg='white')
        dep_label.grid(row=0,column=0,padx=10,sticky=W)

        dep_combo = ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=('times new roman',10,'bold'),state='readonly')
        dep_combo['values'] = ('Select Department','Computer Science','EE','BBA','Finance')
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=3,pady=7,sticky=W)

        # Course
        course_label = Label(current_course_frame,text="Course",font=('times new roman',10,'bold'),bg='white')
        course_label.grid(row=0,column=2,padx=10,sticky=W)

        course_combo = ttk.Combobox(current_course_frame,textvariable=self.var_course,font=('times new roman',10,'bold'),state='readonly')
        course_combo['values'] = ('Select Course','AI','English','SE','Web','Calculas')
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=3,pady=7,sticky=W)

        # Year
        year_label = Label(current_course_frame,text="Year",font=('times new roman',10,'bold'),bg='white')
        year_label.grid(row=1,column=0,padx=10,sticky=W)

        year_combo = ttk.Combobox(current_course_frame,textvariable=self.var_year,font=('times new roman',10,'bold'),state='readonly')
        year_combo['values'] = ('Select Year','2021-22','2022-23','2023-24','2024-25')
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=3,pady=7,sticky=W)


        # Semester
        semester_label = Label(current_course_frame,text="Semester",font=('times new roman',10,'bold'),bg='white')
        semester_label.grid(row=1,column=2,padx=10,sticky=W)

        semester_combo = ttk.Combobox(current_course_frame,textvariable=self.var_sem,font=('times new roman',10,'bold'),state='readonly')
        semester_combo['values'] = ('Select Semester','1st','2nd','3rd','4th','5th','6th')
        semester_combo.current(0)
        semester_combo.grid(row=1,column=3,padx=3,pady=7,sticky=W)

        # ===================================================================================================

        # class student information
        class_student_frame = LabelFrame(left_frame,text='Class Student Information', font=('times new roman',10,"bold"),bg="white", bd=2, fg='darkred', relief=RIDGE)
        class_student_frame.place(x=10, y=120, width=545, height=250)

        # Student ID
        StudentID_label = Label(class_student_frame,text="StudentID:",font=('times new roman',10,'bold'),bg='white')
        StudentID_label.grid(row=0,column=0,padx=10,sticky=W)

        StudentID_entry = ttk.Entry(class_student_frame,textvariable=self.var_id,width=20)
        StudentID_entry.grid(row=0,column=1,padx=5,pady=10,sticky=W)

        # Student Name
        StudentName_label = Label(class_student_frame,text="Student Name:",font=('times new roman',10,'bold'),bg='white')
        StudentName_label.grid(row=0,column=2,padx=10,sticky=W)

        StudentName_entry = ttk.Entry(class_student_frame,textvariable=self.var_name,width=20)
        StudentName_entry.grid(row=0,column=3,padx=5,pady=10,sticky=W)

        # Student Emial
        StudentEmail_label = Label(class_student_frame,text="Student Email:",font=('times new roman',10,'bold'),bg='white')
        StudentEmail_label.grid(row=1,column=0,padx=10,sticky=W)

        StudentEmail_entry = ttk.Entry(class_student_frame,textvariable=self.var_email,width=20)
        StudentEmail_entry.grid(row=1,column=1,padx=5,pady=10,sticky=W)

        # Student roll No:
        StRollNo_label = Label(class_student_frame,text="St Roll No:",font=('times new roman',10,'bold'),bg='white')
        StRollNo_label.grid(row=1,column=2,padx=10,sticky=W)

        StRollNo_entry = ttk.Entry(class_student_frame,textvariable=self.var_roll,width=20)
        StRollNo_entry.grid(row=1,column=3,padx=5,pady=10,sticky=W)

        # gender
        gender_label = Label(class_student_frame,text="Gender",font=('times new roman',10,'bold'),bg='white')
        gender_label.grid(row=2,column=0,padx=10,sticky=W)

        gender_combo = ttk.Combobox(class_student_frame,textvariable=self.var_gender,font=('times new roman',10,'bold'),state='readonly',width=16)
        gender_combo['values'] = ('Gender','Male','Female')
        gender_combo.current(0)
        gender_combo.grid(row=2,column=1,pady=7,sticky=W)

        # Student address:
        StAddress_label = Label(class_student_frame,text="Address:",font=('times new roman',10,'bold'),bg='white')
        StAddress_label.grid(row=2,column=2,padx=10,sticky=W)

        StAddress_entry = ttk.Entry(class_student_frame,textvariable=self.var_add,width=20)
        StAddress_entry.grid(row=2,column=3,padx=5,pady=10,sticky=W)

        # ==========================================================================================================
        # Radiobutton

        self.var_radio1 = StringVar()
        radiobtn1 = ttk.Radiobutton(class_student_frame,variable= self.var_radio1,text='Take Photo Sample',value='Yes')
        radiobtn1.grid(row=4,column=0)

        
        radiobtn2 = ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text='No Photo Sample',value='No')
        radiobtn2.grid(row=4,column=1)
        # =====================================================================

        # button Frames

        btn_frame=Frame(class_student_frame,bd=2,relief=RIDGE,bg='white')
        btn_frame.place(x=0,y=150,width=540,height=30)

        # save buttons
        save_btn = Button(btn_frame,command=self.add_data,text="Save",width=18,font=('times new roman',10,'bold'),bg='blue',fg='white')
        save_btn.grid(row=0,column=0)
        # update button
        update_btn = Button(btn_frame,command=self.update_data,text="Update",width=18,font=('times new roman',10,'bold'),bg='blue',fg='white')
        update_btn.grid(row=0,column=1)
        # delete buttn
        delete_btn = Button(btn_frame,command=self.delete_data,text="Delete",width=18,font=('times new roman',10,'bold'),bg='blue',fg='white')
        delete_btn.grid(row=0,column=2)
        # reset button
        reset_btn = Button(btn_frame,command=self.reset_data,text="Reset",width=17,font=('times new roman',10,'bold'),bg='blue',fg='white')
        reset_btn.grid(row=0,column=3)


        
        btn_frame1=Frame(class_student_frame,bd=2,relief=RIDGE,bg='white')
        btn_frame1.place(x=0,y=180,width=540,height=50)

        # take photo sample
        photo_btn = Button(btn_frame1,command=self.generate_dataset,text="Take photo sample",width=38,height=2,font=('times new roman',10,'bold'),bg='blue',fg='white')
        photo_btn.grid(row=0,column=0)

        # take photo sample
        # photo_btn = Button(btn_frame1,text="Take photo sample",width=35,height=2,font=('times new roman',10,'bold'),bg='blue',fg='white')
        # photo_btn.grid(row=0,column=0)

        # upload photo sample
        upload_btn = Button(btn_frame1,text="Upload photo sample",width=37,height=2,font=('times new roman',10,'bold'),bg='blue',fg='white')
        upload_btn.grid(row=0,column=1)

   

        # ============================================================================================================
        # Right label frame
        right_frame = LabelFrame(main_frame,text='Student Details',  font=('times new roman',12,"bold"),bg="white", fg='darkred', bd=2, relief=RIDGE)
        right_frame.place(x=600, y=10, width=545, height=400)

        # =============      Search System     ==============
        search_frame = LabelFrame(right_frame,bd=2,bg='white',relief=RIDGE,text='Search System',fg='darkred', font=('times new roman',10,"bold"))
        search_frame.place(x=10, y=5, width=520, height=110)

        search_label = Label(search_frame,text='Search By:',font=('times new roman',10,"bold",),bg='red',fg='white')
        search_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)


        search_combo = ttk.Combobox(search_frame,font=('times new roman',10,'bold'),state='readonly')
        search_combo['values'] = ('Select','St_ID','var_roll')
        search_combo.current(0)
        search_combo.grid(row=0,column=1,padx=3,pady=5,sticky=W)   

        search_entry = ttk.Entry(search_frame,width=25)
        search_entry.grid(row=0,column=2,padx=20,pady=10,sticky=W)

        # Search button
        search_btn = Button(search_frame,text="Search",width=18,font=('times new roman',10,'bold'),bg='blue',fg='white')
        search_btn.grid(row=1,column=0, padx=10)
        # ShowAll buttn
        showAll_btn = Button(search_frame,text="Show all",width=18,font=('times new roman',10,'bold'),bg='blue',fg='white')
        showAll_btn.grid(row=1,column=1)

        # =======================      Table Frame       ===========================


        table_frame = LabelFrame(right_frame,bd=2,bg='white',relief=RIDGE)
        table_frame.place(x=10, y=130, width=520, height=235)

        scroll_x = ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.student_table = ttk.Treeview(table_frame,columns=('dep','course','year','sem','id','name','email','var_roll','gender','add','photo'),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading('dep',text='Department')
        self.student_table.heading('course',text='Course')
        self.student_table.heading('year',text='Year')
        self.student_table.heading('sem',text='Semester')
        self.student_table.heading('id',text='ID')
        self.student_table.heading('name',text='Name')
        self.student_table.heading('email',text='Email')
        self.student_table.heading('var_roll',text='roll_no')
        self.student_table.heading('gender',text='Gender')
        self.student_table.heading('add',text='Address')
        self.student_table.heading('photo',text='PhotoSampleStatus')
        self.student_table['show']='headings'

        self.student_table.column('dep',width=100)
        self.student_table.column('course',width=100)
        self.student_table.column('year',width=100)
        self.student_table.column('sem',width=100)
        self.student_table.column('id',width=100)
        self.student_table.column('name',width=100)
        self.student_table.column('email',width=100)
        self.student_table.column('var_roll',width=100)
        self.student_table.column('gender',width=100)
        self.student_table.column('add',width=100)
        self.student_table.column('photo',width=110)
       
        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()


    # ===========   add data   ===================
    def add_data(self):
        if self.var_dep.get() == 'Select Department' or self.var_id.get() == '' or self.var_name.get() == '':
            messagebox.showerror('Error','All fields are required',parent=self.root)
        else:
            
            try:
                conn = mysql.connector.connect(host='localhost',username='root',password='#siba123',database='face_recognizer')           
                my_cursor=conn.cursor()
                my_cursor.execute('insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)',(

                                                        self.var_dep.get(),
                                                        self.var_course.get(),
                                                        self.var_year.get(),
                                                        self.var_sem.get(),
                                                        self.var_id.get(),
                                                        self.var_name.get(),
                                                        self.var_email.get(),
                                                        self.var_roll.get(),
                                                        self.var_gender.get(),
                                                        self.var_add.get(),
                                                        self.var_radio1.get()
                                

                                                ))
                
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo('Success', 'Student added successfully', parent=self.root)

            except Exception as e:
                messagebox.showerror('Error', f'Error: {str(e)}', parent=self.root)
            

    # =========== fetch data  ===========================

    def fetch_data(self):          
        conn = mysql.connector.connect(host='localhost',username='root',password='#siba123',database='face_recognizer')           
        my_cursor=conn.cursor()
        my_cursor.execute('select * from student')
        data = my_cursor.fetchall()

        if len(data) != 0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert('',END,values=i)
            conn.commit()
        conn.close()

    # =========== get cursor  ===========================

    def get_cursor(self,event=''):
        cursor_focus = self.student_table.focus()
        content = self.student_table.item(cursor_focus)
        data = content['values']

        self.var_dep.set(data[0])
        self.var_course.set(data[1])
        self.var_year.set(data[2])
        self.var_sem.set(data[3])
        self.var_id.set(data[4])
        self.var_name.set(data[5])
        self.var_email.set(data[6])
        self.var_roll.set(data[7])
        self.var_gender.set(data[8])
        self.var_add.set(data[9])
        self.var_radio1.set(data[10])

    # ========  update function  ===============

    def update_data(self):
        if self.var_dep.get() == 'Select Department' or self.var_id.get() == '' or self.var_name.get() == '':
            messagebox.showerror('Error','All fields are required',parent=self.root)
        else:
            
            try:
                update = messagebox.askyesno('Update','Do you want to update this student details',parent=self.root)
                if update > 0:
                    conn = mysql.connector.connect(host='localhost',username='root',password='#siba123',database='face_recognizer')           
                    my_cursor=conn.cursor()
                    my_cursor.execute('update student set Dep=%s,Course=%s,Year=%s,Sem=%s,Name=%s,Email=%s,roll_no=%s,Gender=%s,`Add`=%s,PhotoSample=%s where Id=%s',(

                                                            self.var_dep.get(),
                                                            self.var_course.get(),
                                                            self.var_year.get(),
                                                            self.var_sem.get(),
                                                            self.var_name.get(),
                                                            self.var_email.get(),
                                                            self.var_roll.get(),
                                                            self.var_gender.get(),
                                                            self.var_add.get(),
                                                            self.var_radio1.get(),
                                                            self.var_id.get()

                
                                                    ))
                else:
                    if not update:
                        return
                messagebox.showinfo('Success', 'Student updated successfully', parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as e:
                messagebox.showerror('Error', f'Error: {str(e)}', parent=self.root)   


    # ============ delete function  =================

    def delete_data(self):
        if self.var_id.get() == '':
            messagebox.showerror('Error','Student ID must be required',parent=self.root)
        else:
            try:
                delete = messagebox.askyesno('Delete','Do you want to delete this student',parent=self.root)
                if delete > 0:
                    conn = mysql.connector.connect(host='localhost',username='root',password='#siba123',database='face_recognizer')           
                    my_cursor=conn.cursor()
                    sql = 'delete from student where Id=%s'
                    val = (self.var_id.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo('Success', 'Student deleted successfully', parent=self.root)
            except Exception as e:
                messagebox.showerror('Error', f'Error: {str(e)}', parent=self.root)

    # ============ reset function  =================

    def reset_data(self):
        self.var_dep.set('Select Department')
        self.var_course.set('Select Course')
        self.var_year.set('Select Year')
        self.var_sem.set('Select Semester')
        self.var_id.set('')
        self.var_name.set('')
        self.var_email.set('')
        self.var_roll.set('')
        self.var_add.set('')
        self.var_gender.set('Gender')
        self.var_radio1.set('') 

    # ============ take photo sample  =================

    def generate_dataset(self):
        if self.var_dep.get() == 'Select Department' or self.var_id.get() == '' or self.var_name.get() == '':
            messagebox.showerror('Error','All fields are required',parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host='localhost',username='root',password='#siba123',database='face_recognizer')           
                my_cursor=conn.cursor()
                my_cursor.execute('select * from student')
                myresult = my_cursor.fetchall()
                id = 0
                for x in myresult:
                    id += 1
                my_cursor.execute('update student set Dep=%s,Course=%s,Year=%s,Sem=%s,Name=%s,Email=%s,roll_no=%s,Gender=%s,`Add`=%s,PhotoSample=%s where Id=%s',(

                                                            self.var_dep.get(),
                                                            self.var_course.get(),
                                                            self.var_year.get(),
                                                            self.var_sem.get(),
                                                            self.var_name.get(),
                                                            self.var_email.get(),
                                                            self.var_roll.get(),
                                                            self.var_gender.get(),
                                                            self.var_add.get(),
                                                            self.var_radio1.get(),
                                                            self.var_id.get()==str(id+1)

                
                                                    ))
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()
           
                # load predefined data on face frontals from opencv
                face_classifier = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

                def face_cropped(img):
                    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray,1.1,4)
                    # scaling factor = 1.1
                    # Minimum Neighbors = 5
                    # x,y,w,h = faces
                    for (x,y,w,h) in faces:
                        face_cropped = img[y:y+h,x:x+w]
                        return face_cropped
                
                cap = cv2.VideoCapture(0)
                img_id = 0
                while True:
                    ret,my_frame = cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id += 1
                        face = cv2.resize(face_cropped(my_frame),(450,450))
                        face = cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                        file_name_path = 'data/user.'+str(id)+'.'+str(img_id)+'.jpg'
                        cv2.imwrite(file_name_path,face)
                        cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                        cv2.imshow('Cropped Face',face)
                    if cv2.waitKey(1) == 13 or int(img_id) == 100:
                        break
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo('Result','Generating dataset completed!!!')

            except Exception as e:
                messagebox.showerror('Error', f'Error: {str(e)}', parent=self.root)

            


                
       
                                  

    




       



if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()