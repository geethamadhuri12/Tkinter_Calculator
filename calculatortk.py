import tkinter as tk
def click(x):
    Entry.insert(tk.END,x)
def clear():
    Entry.delete(0,tk.END)
def calc():
    try:
        result=eval(Entry.get())
        Entry.delete(0,tk.END)
        Entry.insert(0,result)
    except:
        Entry.delete(0,tk.END)
        Entry.insert(0,"Error")
def delete():
    current = Entry.get()
    Entry.delete(0, tk.END)
    Entry.insert(0, current[:-1])
        
root=tk.Tk()
root.title("Calculator")
root.configure(bg="black")
root.resizable(False,False)
Entry=tk.Entry(root,text=("Arial",20),bg="blue",fg="white",bd=0,justify="right")
Entry.grid(row=0,column=0,columnspan=4)

buttons=[
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
    ]
r=1
c=0
for b in buttons:
    cmd=calc if b=="=" else lambda x=b:click(x)
    tk.Button(root,text=b,command=cmd,font=("Arial",20),bg="yellow" if b in "+ - * /" else "blue", fg="white",bd=0).grid(row=r,column=c,padx=4,pady=4,ipadx=5,ipady=5)
    c=c+1
    if c==4:
        c=0
        r=r+1
tk.Button(root,text="c",command=clear,bg="red",fg="white",bd=5,width=15,height=3).grid(row=r,column=0,columnspan=2)
tk.Button(root,text="del",command=delete,bg="orange",fg="white",bd=5,width=15,height=3).grid(row=r,column=2,columnspan=2)
root.mainloop()
