import tkinter as tk

def validate_input(inserted_text):
    # Restrict input to only valid calculator characters
    return inserted_text in "0123456789+-×÷()."

def send_numbers(btn):
    text = btn.cget("text")
    entry.insert(tk.INSERT, text)
    # Enable operators and equals button
    for b in [btn4, btn8, btn12, btn16, btn20]:
        b.config(state="normal")
    
def send_operators(btn):
    text = btn.cget("text")
    entry.insert(tk.INSERT, text)
    # Disable operators and equals right after an operator is pressed
    for b in [btn4, btn8, btn12, btn16, btn20]:
        b.config(state="disabled")

def evaluate():
    equation = entry.get()
    if equation != "":
        entry.delete(0, tk.END)
        # Cleanly replace display characters with math operators
        cleaned_equation = equation.replace("×", "*").replace("÷", "/")
        try:
            total = eval(cleaned_equation)
            entry.insert(tk.END, total)
        except Exception:
            entry.insert(tk.END, "Error")

def bracket_giving():
    if entry.get().count('(') - entry.get().count(')') == 0:
        entry.insert(tk.INSERT, "(")
    else:
        entry.insert(tk.INSERT, ")")

def all_clear():
    if entry.get() != "":
        entry.delete(0, tk.END)

root = tk.Tk()
root.title("Calculator")
root.geometry("700x700")
vcmd = root.register(validate_input)

frame = tk.Frame(root, width=500, height=500, bg="white", padx=20, pady=10)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Added safe check to backspace lambda (btn3)
btn1 = tk.Button(frame, text="Exit", width=5, height=2, font="10", command=lambda: root.destroy())
btn2 = tk.Button(frame, text="AC", width=5, height=2, font="10", command=all_clear)
btn3 = tk.Button(frame, text="⌫", width=5, height=2, font="10", command=lambda: entry.delete(entry.index(tk.INSERT)-1, entry.index(tk.INSERT)) if entry.index(tk.INSERT) > 0 else None)
btn4 = tk.Button(frame, text="÷", width=5, height=2, font="10", command=lambda: send_operators(btn4))
btn5 = tk.Button(frame, text="1", width=5, height=2, font="10", command=lambda: send_numbers(btn5))
btn6 = tk.Button(frame, text="2", width=5, height=2, font="10", command=lambda: send_numbers(btn6))
btn7 = tk.Button(frame, text="3", width=5, height=2, font="10", command=lambda: send_numbers(btn7))
btn8 = tk.Button(frame, text="×", width=5, height=2, font="10", command=lambda: send_operators(btn8))
btn9 = tk.Button(frame, text="4", width=5, height=2, font="10", command=lambda: send_numbers(btn9))
btn10 = tk.Button(frame, text="5", width=5, height=2, font="10", command=lambda: send_numbers(btn10))
btn11 = tk.Button(frame, text="6", width=5, height=2, font="10", command=lambda: send_numbers(btn11))
btn12 = tk.Button(frame, text="-", width=5, height=2, font="10", command=lambda: send_operators(btn12))
btn13 = tk.Button(frame, text="7", width=5, height=2, font="10", command=lambda: send_numbers(btn13))
btn14 = tk.Button(frame, text="8", width=5, height=2, font="10", command=lambda: send_numbers(btn14))
btn15 = tk.Button(frame, text="9", width=5, height=2, font="10", command=lambda: send_numbers(btn15))
btn16 = tk.Button(frame, text="+", width=5, height=2, font="10", command=lambda: send_operators(btn16))
btn17 = tk.Button(frame, text="()", width=5, height=2, font="10", command=bracket_giving)
btn18 = tk.Button(frame, text="0", width=5, height=2, font="10", command=lambda: send_numbers(btn18))
btn19 = tk.Button(frame, text=".", width=5, height=2, font="10", command=lambda: send_numbers(btn19))
btn20 = tk.Button(frame, text="=", width=5, height=2, font="10", state="disabled", command=evaluate)

entry = tk.Entry(frame, bg="black", fg="white", justify="right", font=(20), validate="key", validatecommand=(vcmd, "%S"))

entry.grid(row=0, column=0, columnspan=4, sticky="ew", pady=5, ipady=10)
btn1.grid(row=1, column=0)
btn2.grid(row=1, column=1)
btn3.grid(row=1, column=2)
btn4.grid(row=1, column=3)
btn5.grid(row=2, column=0)
btn6.grid(row=2, column=1)
btn7.grid(row=2, column=2)
btn8.grid(row=2, column=3)
btn9.grid(row=3, column=0)
btn10.grid(row=3, column=1)
btn11.grid(row=3, column=2)
btn12.grid(row=3, column=3)
btn13.grid(row=4, column=0)
btn14.grid(row=4, column=1)
btn15.grid(row=4, column=2)
btn16.grid(row=4, column=3)
btn17.grid(row=5, column=0)
btn18.grid(row=5, column=1)
btn19.grid(row=5, column=2)
btn20.grid(row=5, column=3)

root.mainloop()

