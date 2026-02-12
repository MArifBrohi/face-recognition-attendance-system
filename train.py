from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
# import PIL
# from student import Student
import os
from tkvideo import tkvideo
import numpy as np
import cv2
from tkinter import messagebox



class Train:

    def __init__(self,root):
        self.root = root
        self.root.geometry("1200x600")
        self.root.title("Training Data")

        # Define font styles
        # title_font = ("Monospace", 25, "bold")
        label_font = ("Arial", 24, "italic")

        title_lbl = Label(self.root, text = "Training Student Data", font= label_font, bg="gray", fg="darkred")
        title_lbl.place(x=0, y=0, width=1200, height=45)

        lbvideo = Label(self.root)
        lbvideo.place(x=0, y=42)  # Adjust x and y coordinates as needed
        video_path = r'videos\facial.mp4'
        player = tkvideo(video_path, lbvideo, loop=1, size=(1200, 400))
        player.play()

        # background image
        bg_img = Label(self.root, bg="black")
        bg_img.place(x=0, y=445, width=1200, height=154)

        # button to train data
        b5_5 = Button(self.root, text="TRAIN DATA", command=self.train_classifier,font=('times new roman',25,'bold'),cursor="hand2",  bg="darkblue", fg="white")
        b5_5.place(x=0, y=500, width=1200, height=60)

    
    def train_classifier(self):
        data_dir = "data"
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        faces = []
        ids = []

        for image in path:
            img = Image.open(image).convert('L') # convert to grayscale
            imageNp = np.array(img, 'uint8')
            id = int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training", imageNp)
            cv2.waitKey(1) == 13

        ids = np.array(ids)

        # Train the classifier and save the model

        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training dataset completed!!")






     











if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()