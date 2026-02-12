from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import PIL
from datetime import datetime
from time import strftime
# from student import Student
import mysql.connector
import os
from tkvideo import tkvideo
import numpy as np
import cv2
from tkinter import messagebox

class Face_Recognizer:

    def __init__(self,root):
        self.root = root
        self.root.geometry("1200x600")
        self.root.title("Face Recognition")

      # Define font styles
        # title_font = ("Monospace", 25, "bold")
        label_font = ("Arial", 20, "italic")

        title_lbl = Label(self.root, text = "========== Face Recognition =========", font= label_font, bg="white", fg="green")
        title_lbl.place(x=0, y=0, width=1200, height=45)

        # 1st image

        img1 = Image.open(r"Images\faceDetect\face-recognition.jpg")

        img1 = img1.resize((600, 600), PIL.Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl1 = Label(self.root, image=self.photoimg1)
        f_lbl1.place(x=0, y=47, width=600, height=600)

        # 2nd image

        img2 = Image.open(r"Images\faceDetect\2499052.jpg")

        img2 = img2.resize((600, 600), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        
        f_lbl2 = Label(self.root, image=self.photoimg2)
        f_lbl2.place(x=600, y=47, width=600, height=600)

        # adding button
        b1 = Button(f_lbl2, text="Face Recognition",command=self.face_recognizer, cursor="hand2", font=('times new roman',18), bg="darkblue", fg="white")
        b1.place(x=190, y=500, width=220, height=45)

    # ========= Attendace ==========

    def mark_attendance(self,i,r,n,d):
        with open("attendace_data.csv","r+",newline="\n") as file:
            myDataList = file.readlines()
            nameList = []
            for line in myDataList:
                entry = line.split((","))
                nameList.append(entry[0])
            if ((i not in nameList) and (r not in nameList) and (n not in nameList) and (d not in nameList)):
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")
                file.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")

        




    # ========== Face Recognition =========

    def face_recognizer(self):
        def draw_boundray(img,classifier,scaleFactor,minNeighbors,color,text,clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image,scaleFactor,minNeighbors)
                
            coords = []
                
            for (x,y,w,h) in features:
                cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                id,predict = clf.predict(gray_image[y:y+h,x:x+w])
                confidence = int((100*(1-predict/300)))

                conn = mysql.connector.connect(host='localhost',username='root',password='#siba123',database='face_recognizer')           
                my_cursor=conn.cursor()

                my_cursor.execute("select Id from student where Id="+str(id))
                i = my_cursor.fetchone()
                i = "+".join(i)

                my_cursor.execute("select Name from student where Id="+str(id))
                n = my_cursor.fetchone()
                n = "+".join(n)

                my_cursor.execute("select roll_no from student where Id="+str(id))
                r = my_cursor.fetchone()
                r = "+".join(r) 

                my_cursor.execute("select Dep from student where Id="+str(id))
                d = my_cursor.fetchone()
                d = "+".join(d)


                if confidence>77:
                    cv2.putText(img,f"Id: {i}",(x,y-77),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Roll No: {r}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Name: {n}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Dep: {d}",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    self.mark_attendance(i,r,n,d)
                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img,"Unknown Face",(x,y-55),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,0,255),3)

                coords = [x,y,w,h]
            return coords
            
        def recognize(img,clf,faceCascade):
            coords = draw_boundray(img,faceCascade,1.1,10,(255,25,255),"Face",clf)
            return img
            
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_capture = cv2.VideoCapture(0)

        while True:
            ret,img = video_capture.read()
            img = recognize(img,clf,faceCascade)
            cv2.imshow("Welcome to Face Recognition",img)

            if cv2.waitKey(1) == 13:
                break
        video_capture.release()
        cv2.destroyAllWindows()



    

       


























if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognizer(root)
    root.mainloop()