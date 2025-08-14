from tkinter import *
#creating the window
window = Tk()
#Giving the window a title
window.title("My First Tkinker App")
window.geometry("600x400")  # Setting the window size

#adding text label to the app
textLabel = Label(window,text= "My Text in the tkinter window", fg="blue")
textLabel.pack(pady=10)

#button``
def onClick():
    print("You clicked me!")
    textLabel['text'] = "You clicked the button!"
Button(window, text="click me",fg="red", command=onClick).pack(pady=5)



#entry1
entry1 = Entry(window, width=30)
entry1.pack(pady=5)
#text1
myLabel = Label(window, text="",fg="blue")
myLabel.pack(pady=5) 
#button2
def getUserInput():
    userInput = entry1.get()
    myLabel['text'] = "You entered: " + userInput

Button(window,text="Get user input",command= getUserInput).pack(pady=5)

textField = Text(window, height=10, width=30)
textField.pack(pady=5)

leftFrame = Frame(window,bg="lightblue", width=200, height=200)
leftFrame.pack(side=LEFT, padx=10, pady=10)
#rightFrame
rightFrame = Frame(window,bg="lightgreen", width=200, height=200)
rightFrame.pack(side=RIGHT, padx=10, pady=10)

#checkbox
var1 = BooleanVar()
check1 = Checkbutton(leftFrame, text="Check me", fg="blue", variable=var1)
print(var1.get())  # This will print the initial value of var1 (False)
check1.pack(pady=5)
check2 = Checkbutton(leftFrame, text="Check me too", fg="green")
check2.pack(pady=5)

#radio buttons
var2 = StringVar()
radio1 = Radiobutton(rightFrame, text="Option 1", variable=var2, value="Option 1")
radio1.pack(pady=5)
radio2 = Radiobutton(rightFrame, text="Option 2", variable=var2, value="Option 2")
radio2.pack(pady=5)

#combobox
from tkinter import ttk
var3 = StringVar()
combo1 = ttk.Combobox(rightFrame, textvariable=var3, values=["Option A", "Option B", "Option C"])
combo1.set("Select an option")  # Setting a default value
combo1.bind("<<ComboboxSelected>>", lambda event: print(f"Selected: {var3.get()}"))
combo1.pack(pady=5)

#dialog box
from tkinter import messagebox
# Button(window, text="Show Dialog", command=showDialog).pack(pady=5)
def showDialog():
    messagebox.showinfo("Dialog", "This is a dialog box!")
    messagebox.showwarning("Dialog", "This is a warning box!")
    messagebox.showerror("Dialog", "This is an error box!")

daiblogButton = Button(leftFrame, text="show message", command=showDialog)
daiblogButton.pack(pady=5)


#running the application
window.mainloop()