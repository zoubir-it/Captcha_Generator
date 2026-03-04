import random 

import string

from tkinter import *

root = Tk()
root.title("Captcha Generator")
root.geometry("400x600+900+200")
root.resizable(0,0)
header_frame =Frame(root)
header_frame.pack()

main_frame = Frame(root)
main_frame.pack(fill="both", expand=True)


def generate_word():
    length = 6
    word = string.ascii_letters + string.digits
    
    return "".join(random.choices(word, k=length))


attempts = 0
max_attempts = 3
    

label = Label(header_frame, text="CAPTCHA GENERATOR", font=("arial",15))
label.pack(pady=20)

captcha_label = Label(main_frame, text=generate_word(), width=18, height=3, font=("arial",15))
captcha_label.pack(pady=20)

Label(main_frame, text="check this to enter", font=("arial", 10)).pack(pady=5)
captcha_entry = Entry(main_frame, font=("arial", 14))
captcha_entry.pack(pady=5)

result_label = Label(main_frame, text="", font=("arial", 16))
result_label.pack(pady=10)



current_word = ""
def start_game():
    global current_word, attempts
    current_word = generate_word()
    attempts = 0
    captcha_label.config(text=current_word)
    captcha_entry.delete(0, END)
    result_label.config(text="")
    try_button.pack_forget()

try_button = Button(main_frame, text="Try Agian", command=start_game)


def submit_code():

    global attempts
    user_input = captcha_entry.get()
            
    if user_input == current_word:
        #captcha_entry.delete(0, END)
        result_label.config(text="valid, you can enter")
        return
        
    captcha_entry.delete(0, END)
    attempts += 1
    remaining = max_attempts - attempts
    if remaining > 0:
        result_label.config(text=f"invalid, {remaining} attemps left")
    else:
        result_label.config(text="your chances are over")
        
        try_button.pack()
        


Button(main_frame, text="submit", command=submit_code).pack(pady=10)





start_game()
root.mainloop()

