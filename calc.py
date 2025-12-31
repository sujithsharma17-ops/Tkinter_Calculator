import tkinter as tk
root = tk.Tk()
root.title("Calculator")
root.configure(bg="black")
root.resizable(True,True)
entry = tk.Entry(root, 
           width=40,
           borderwidth=5,
           bg="black",
           fg="white",
           font=("Arial", 18),
           justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10,ipady=10)
def press(v):
    entry.insert(tk.END, v)
def clear():
     entry.delete(0, tk.END)
def calc():
     try:
         result = str(eval(entry.get()))
         entry.delete(0, tk.END)
         entry.insert(0, result)
     except:
         entry.delete(0, tk.END)
         entry.insert(0, "Error")
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    ".", "0", "=", "+"
]
r = 1
c = 0
for b in buttons:
    cmd =calc if b == "=" else lambda x=b: press(x)
    tk.Button(
        root, 
        text=b,
        command=cmd,
        font=("Arial", 14),
        width=5,
        height=2,
        bg="gray",
        fg="white",
        bd=0
    ).grid(row=r, column=c, padx=5, pady=5)
    c += 1
    if c > 3:
        c = 0
        r += 1
tk.Button(
    root,
    )