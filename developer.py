from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
from tkvideo import tkvideo
import mysql.connector
import cv2

import PIL

class Developer:    
    def __init__(self,root):
        self.root = root
        self.root.geometry("1200x600")
        self.root.title("Developer")


         # Define font styles
        # title_font = ("Monospace", 25, "bold")
        label_font = ("Arial", 20, "italic")

        title_lbl = Label(self.root, text = "About Developers", font= label_font, bg="white", fg="darkred")
        title_lbl.place(x=0, y=0, width=1200, height=45)

        lbvideo = Label(self.root)
        lbvideo.place(x=0, y=42)  # Adjust x and y coordinates as needed
        video_path = r'videos\Welcome.mp4'
        player = tkvideo(video_path, lbvideo, loop=1, size=(1200, 600))
        player.play()




if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()