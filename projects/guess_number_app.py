from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk


#create the window
window = Tk()
window.title("Guess the number app")
#setting the windows size
window.geometry("400x600")

img_name = r"projects\engitech3.jpg"
img = Image.open(img_name).resize((300, 100))
img = ImageTk.PhotoImage(img)
label = Label(window, image=img)
label.pack(pady=20)

#heading
heading = Label(window, text="Guess The Number Game!", font=("Arial", 18, "bold"))
heading.pack(pady=10)

import random
secret_number = random.randint(1, 100)
attempts_left = 10

def check_guess():
    global attempts_left
    guess = entry.get()
    if not guess.isdigit():
        messagebox.showerror("Error", "Please enter a valid number.")
        return
    guess = int(guess)
    if guess < 1 or guess > 100:
        messagebox.showerror("Error", "Number must be between 1 and 100.")
        return
    if guess == secret_number:
        messagebox.showinfo("Congratulations!", f"You guessed the number right! {secret_number} is the correct number.")
        # reset_game()
    elif guess < secret_number:
        attempts_left -= 1
        messagebox.showinfo("Wrong",f"Your guess is too low. Guess again, Attempts left: {attempts_left}")
    elif guess > secret_number:
        attempts_left -= 1
        messagebox.showinfo("Wrong",f"Your guess is too high. Guess again, Attempts left: {attempts_left}")
    if attempts_left <= 0:
        messagebox.showerror("Game Over", f"You have no attempts left. The number was {secret_number}.")
        # reset_game()

def reset_game():
    global secret_number, attempts_left
    secret_number = random.randint(1, 100)
    attempts_left = 10
    entry.delete(0, END)
    messagebox.showinfo("Game Reset", "The game has been reset. You can start guessing again.")

#Guide
guide_text = Label(window, text="Guess a number between 1 and 100", font=("Arial", 14))
guide_text.pack(pady=10)
#input field
entry = Entry(window, width=30, highlightthickness=1)
entry.pack(pady=10)

#button
button = Button(window, font=("Arial", 14, "bold"), text="Guess", fg="white", bg="green", width=30, command=check_guess)
button.pack(pady=10)

#Reset button
reset_button = Button(window, font=("Arial", 14, "bold"), text="Reset", fg="white", bg="red", width=30)
reset_button.pack(pady=10)

window.mainloop()

