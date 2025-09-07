from tkinter import *

# constants
WINDOW_WIDTH = 300
WINDOW_HEIGHT = 500
SIGNS = ["+", "-", "*", "/"]

# global variables
hold_num1 = None
hold_num2 = None
hold_sign = None
answers = None

# functions
def n_button(num):
    global hold_num1
    global hold_num2 
    global hold_sign
    if isinstance(num, int) and hold_sign is None:
        if hold_num1 is None:
            hold_num1 = num
            print(num)
        else:
            hold_num1 = int(str(hold_num1) + str(num))
            print(num)
    elif isinstance(num, int) and hold_num1 is not None and hold_sign is not None:
        if hold_num2 is None:
            hold_num2 = num
            print(num)
        else:
            hold_num2 = int(str(hold_num2) + str(num))
            print(num)
        answer()
        print(f"{hold_num1} {hold_sign} {hold_num2}")
    elif isinstance(num, str) and hold_num1 is not None:
        hold_sign = num
        print(f"{hold_num1} {hold_sign}")
        answer()
    update_display()

def eq_button():
    global hold_num1
    global hold_num2
    global hold_sign
    global answers
    if answers == "Error":
        clear()
    hold_num1 = answers
    answers = None
    hold_num2 = None
    hold_sign = None
    update_display()

def answer():
    global hold_num1
    global answers
    global hold_num2 
    global hold_sign
    if hold_num1 is not None and hold_num2 is not None and hold_sign is not None:
        if hold_sign == "/" and hold_num2 == 0:
            print("Error: Division by zero")
            answers = "Error"
            return
        elif hold_sign == "+":
            result = hold_num1 + hold_num2
        elif hold_sign == "-":
            result = hold_num1 - hold_num2
        elif hold_sign == "*":
            result = hold_num1 * hold_num2
        elif hold_sign == "/":
            result = hold_num1 / hold_num2
        print(f"{hold_num1} {hold_sign} {hold_num2} = {result}")
        answers = result

def clear():
    global hold_num1
    global hold_num2 
    global hold_sign
    global answers
    hold_num1 = None
    hold_num2 = None
    hold_sign = None
    answers = None
    update_display()
    print("Cleared")

def update_display():
    if "screen" in globals():
        screen.update()
    else:
        screen = Label(window,
                    text=f"{hold_num1 if hold_num1 is not None else ''} {hold_sign if hold_sign is not None else ''} {hold_num2 if hold_num2 is not None else ''} {"= "+ str(answers) if answers is not None else ''}", 
                    font=("Arial", 20),
                    bg="white", 
                    width=17, 
                    height=2)
        screen.place(x = 10, y = 10)

# main window
window = Tk()
window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
window.title("Calculator")

#display

update_display()
    

#buttons
for i in range(0, 10):
    num_button = Button(window, 
                    text=str(i), 
                    command= lambda num = i: n_button(num),
                    font=("Arial", 10),
                    height=2, 
                    width=4
                    )
    if i == 0:
        x = 10
        y = WINDOW_HEIGHT - 50
        num_button.place(x = x, y = y)
        continue
    row = (i-1)//3
    col = (i-1)%3
    x = col * WINDOW_WIDTH//4 + 10
    y = 400 - row * WINDOW_HEIGHT//8
    num_button.place(x = x, y = y)

for i in range(4):
    action_button = Button(window, 
                    text=SIGNS[i], 
                    command= lambda sign = SIGNS[i]: n_button(sign), 
                    font=("Arial", 10),
                    height=2, 
                    width=4)  
    action_button.place(x = 3 * WINDOW_WIDTH//4 + 10, y = 275 + i * 60)

eql_button = Button(window,
                text="=", 
                command= eq_button, 
                font=("Arial", 10),
                height=2, 
                width=4)
eql_button.place(x = 2 * WINDOW_WIDTH//4 + 10, y = WINDOW_HEIGHT - 50)  

clear_button = Button(window,
                text="C", 
                command= clear, 
                font=("Arial", 10),
                height=2, 
                width=4)
clear_button.place(x = WINDOW_WIDTH//4 + 10, y = WINDOW_HEIGHT - 50)

# main loop
window.mainloop()
