from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import PIL
import os
from tkinter import messagebox
from student import Student
from train import Train
from face_recognition import Face_Recognizer
from attendance import Attendance
from developer import Developer


class Face_Recognition:

    def __init__(self,root):
        self.root = root
        self.root.geometry("1200x600")
        self.root.title("Face Recognition System")

        title_lbl = Label(self.root, text = "Face Detection Attendance System", font= ("Arial", 24, "italic"), bg="WHITE", fg="darkred")
        title_lbl.place(x=0, y=0, width=1200, height=45)

        # 1st image

        img1 = Image.open(r"Images\facial2.jpg")

        # ANTIALIAS was removed in Pillow 10.0.0 (after being deprecated through many previous versions). 
        # Now you need to use PIL.Image.LANCZOS or PIL.Image.Resampling.LANCZOS.

        # (This is the exact same algorithm that ANTIALIAS referred to, you just can no longer access it through the name ANTIALIAS.)

        img1 = img1.resize((600, 150), PIL.Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl1 = Label(self.root, image=self.photoimg1)
        f_lbl1.place(x=0, y=47, width=600, height=150)


        # 2nd image

        img2 = Image.open(r"Images\FacialRecongnition.jpg")
        
        img2 = img2.resize((600, 150), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl2 = Label(self.root, image=self.photoimg2)
        f_lbl2.place(x=600, y=47, width=600, height=150)


        # adding background image

        img3 = Image.open(r"Images\bgImage.jpg")
 
        img3 = img3.resize((1200, 600), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=150, width=1200, height=600)
        

        # student button

        img4 = Image.open(r"Images\studentDetails.png")

        img4 = img4.resize((150, 150), Image.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1 = Button(bg_img, image=self.photoimg4, command=self.student_details,cursor="hand2")
        b1.place(x=100, y=50, width=150, height=150)

        b1_1 = Button(bg_img, text="Student Details", command=self.student_details,cursor="hand2" ,bg="brown", fg="white")
        b1_1.place(x=100, y=170, width=150, height=30)


        # face detection button

        img5 = Image.open(r"Images\face_detection.png")         

        img5 = img5.resize((150, 150), Image.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b2 = Button(bg_img,command=self.face_data,image=self.photoimg5, cursor="hand2")
        b2.place(x=350, y=50, width=150, height=150)

        b2_2 = Button(bg_img, command=self.face_data ,text="Detect Face", cursor="hand2",bg="brown", fg="white")
        b2_2.place(x=350, y=170, width=150, height=30)


        # Attendance button

        img6 = Image.open(r"Images\attendace.jpg")

        img6 = img6.resize((150, 150), Image.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b3 = Button(bg_img, image=self.photoimg6, command=self.attendance_data,cursor="hand2")
        b3.place(x=600, y=50, width=150, height=150)

        b3_3 = Button(bg_img, text="Attendance",command=self.attendance_data, cursor="hand2", bg="brown", fg="white")
        b3_3.place(x=600, y=170, width=150, height=30)


        #  Help desk button

        img7 = Image.open(r"Images\helpDesk.png")

        img7 = img7.resize((150, 150), Image.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b4 = Button(bg_img, image=self.photoimg7, cursor="hand2")
        b4.place(x=850, y=50, width=150, height=150)

        b4_4 = Button(bg_img, text="Help Desk", cursor="hand2", bg="brown", fg="white")
        b4_4.place(x=850, y=170, width=150, height=30) 

        # down layer 

        # Train data button

        img8 = Image.open(r"Images\trainData.png")

        img8 = img8.resize((150, 150), Image.LANCZOS)
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b5 = Button(bg_img, command=self.train_data ,image=self.photoimg8, cursor="hand2")
        b5.place(x=100, y=250, width=150, height=150)

        b5_5 = Button(bg_img,command=self.train_data ,text="Train Data", cursor="hand2",  bg="brown", fg="white")
        b5_5.place(x=100, y=370, width=150, height=30)

        # photos botton
        img9 = Image.open(r"Images\photos.jpeg")

        img9 = img9.resize((150, 150), Image.LANCZOS)
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b6 = Button(bg_img, image=self.photoimg9, command=self.open_img,cursor="hand2")
        b6.place(x=350, y=250, width=150, height=150)

        b6_6 = Button(bg_img,command=self.open_img ,text="Photo Gallery", cursor="hand2", bg="brown", fg="white")
        b6_6.place(x=350, y=370, width=150, height=30)



        # Developer button

        img10 = Image.open(r"Images\developer.jpg")

        img10 = img10.resize((150, 150), Image.LANCZOS)
        self.photoimg10 = ImageTk.PhotoImage(img10)

        b7 = Button(bg_img,command=self.developer_data,image=self.photoimg10, cursor="hand2")
        b7.place(x=600, y=250, width=150, height=150)

        b7_7 = Button(bg_img, command=self.developer_data,text="Developer", cursor="hand2",  bg="brown", fg="white")
        b7_7.place(x=600, y=370, width=150, height=30)


        # exit button

        img11 = Image.open(r"Images\exit.png")

        img11 = img11.resize((150, 150), Image.LANCZOS)
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b8 = Button(bg_img,command=self.iExit ,image=self.photoimg11, cursor="hand2")
        b8.place(x=850, y=250, width=150, height=150)

        b8_8 = Button(bg_img,command=self.iExit ,text="Exit", cursor="hand2",  bg="brown", fg="white")
        b8_8.place(x=850, y=370, width=150, height=30)

    # =========== open images =============
    def open_img(self):
        os.startfile("data")

    def iExit(self):
        self.iExit = messagebox.askyesno("Face Recognition", "Are you sure you want to exit?", parent=self.root)
        if self.iExit > 0:
            self.root.destroy()
        else:
            return

        


    # ========    Function student details =================
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    # ========    Function train data =================
    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    # ========    Function face recognition =================
    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognizer(self.new_window)

    # ========    Function attendance =================
    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def developer_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)

    







        


      













if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()