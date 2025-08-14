from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

#window
window = Tk()
window.title("Biography App")
window.geometry("400x600")  # Setting the window size

#image 
image_name = r'projects\engitech3.jpg'
img = Image.open(image_name).resize((300,100))

img = ImageTk.PhotoImage(img)
label = Label(window, image=img)
label.pack(pady=20)

#heading
heading = Label(window, text="Biography Generator App", font=("Arial", 16, "bold"))
heading.pack(pady=10)

name_var = StringVar()
email_var = StringVar()
gender_var = StringVar()
age_var = IntVar()
school_var = StringVar()
class_var = StringVar()

fields = [
    ("Name",name_var), 
   ( "Email", email_var), 
   ( "Gender",gender_var), 
    ("Age",age_var), 
    ("School",school_var), 
    ("Class", class_var)
    ]

for text_label, var in fields:
    Label(window,text=text_label, anchor="w").pack(fill="x",padx=20)
    Entry(window, highlightthickness=1, textvariable=var ).pack(fill="x", padx=20, pady=5)


def save_data():
   if not all([
       name_var.get(), 
       email_var.get(),
       gender_var.get(),
       age_var.get(), 
       school_var.get(),
       class_var.get()
       ]):
       messagebox.showerror("Error","Please fill all the field, so we can generate your biography")
       return
   with open("bio.txt","w") as file:
       file.write(
        f"""
        My Biography
        ******************************************        
        My name is {name_var.get()}, I am {age_var.get()} years old, my email is {email_var.get()}, I am in class {class_var.get()} at {school_var.get()}.
        Thank you.          
        """)
   messagebox.showinfo("Success","Biography Generated")

submit_button = Button(window, text="Submit", bg="green", fg="white", width=30, command=save_data)
submit_button.pack(pady=15)

window.mainloop()
