from tkinter import *
from tkinter import messagebox
import tkinter as tk
import urllib.request
import sys
from PIL import ImageTk, Image
import os

class Window(Frame):
    def __init__(self, master=None):
        Frame.__init__(self, master)
        self.master = master
        self.pack(fill=BOTH, expand=1)
        
        self.url = tk.StringVar()  
        self.returnCode = tk.StringVar()
        self.dogimg = None
        self.doglabel = None
        
        def check_website(*args):
            try:
                if not self.url.get().strip():  # Check if URL is empty
                    messagebox.showerror("Error", "Please enter a website URL!")
                    return
                
                value = f"https://www.{self.url.get().strip()}" # so there isn't any trailing whitespaces
                
                with urllib.request.urlopen(value, timeout=5) as response:
                    status_code = response.getcode()
                    if status_code == 200:
                        self.returnCode.set(f'Status is UP. YAY!')
                        if self.doglabel:
                            self.doglabel.destroy()
                        self.dogimg = ImageTk.PhotoImage(Image.open("happy.jpg"))
                        self.doglabel = Label(root, image=self.dogimg)
                        self.doglabel.place(x=150, y=40)
                    elif status_code == 400:
                        self.returnCode.set(f'Bad request')
                        self.dogimg = ImageTk.PhotoImage(Image.open("sad.webp"))
                        self.doglabel = Label(root, image=self.dogimg)
                        self.doglabel.place(x=50, y=40)
                    elif status_code == 500:
                        self.returnCode.set(f'Server is down')
                        self.dogimg = ImageTk.PhotoImage(Image.open("sad.webp"))
                        self.doglabel = Label(root, image=self.dogimg)
                        self.doglabel.place(x=50, y=40)
                        
                    
            except Exception as e:
                self.returnCode.set(f'Status: {e}')
                self.dogimg = ImageTk.PhotoImage(Image.open("sad.webp"))
                self.doglabel = Label(root, image=self.dogimg)
                self.doglabel.place(x=150, y=40)
        
        tk.Label(root, text="Enter website (without https://www.):").place(x=150, y=270)
        tk.Entry(root, width=40, textvariable=self.url).place(x=150, y=305)
        tk.Button(root, text='Check Website', command=check_website).place(x=400, y=300)
        tk.Label(root, textvariable=self.returnCode, font=('Helvetica', 14, 'bold')).place(x=50, y=350)
        
        
        root.bind('<Return>', check_website)

    def exitProgram(self):
        exit()

root = tk.Tk()
app = Window(root)
root.title("Website UP or DOWN Checker")
# img = ImageTk.PhotoImage(Image.open("detective.jpg"))
# imgLabel = Label(root, image=img).place(x=50, y= 50)
root.geometry('650x400')
root.mainloop()