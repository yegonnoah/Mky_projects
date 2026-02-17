from tkinter import *
import tkinter as ttk
import random

class chatbot:
    def __init__(self,root):
        self.root = root
        self.root.geometry("700x600+250+10")
        self.root.title("My Bot")
        self.root.bind('<Return>',self.ent_funt)

        #title
        lbl_title = Label(self.root,text="Bot Developed By Noah Kip.",font=("times new roman",20,"bold"))
        lbl_title.place(x=130,y=10)

        #main Frame
        main_frame= Frame(self.root,bd=2,relief=RAISED,bg="green")
        main_frame.place(x=0,y=60,width=700,height=400)

        #text area
        self.scroll_y = ttk.Scrollbar(main_frame,orient=VERTICAL)
        self.text = Text(main_frame,width=65,height=20,font=("arial",14),relief=RAISED,
                         yscrollcommand=self.scroll_y.set)
        self.scroll_y.pack(side=RIGHT,fill=Y)
        self.text.pack()

        #search
        lbl_search = Label(self.root,text="Search Here",font=("times new roman",20,"bold"))
        lbl_search.place(x=20,y=470)

        #Entry
        self.ent = StringVar()
        self.entry = ttk.Entry(self.root,textvariable=self.ent,font=("times new roman",15,"bold"))
        self.entry.place(x=200,y=470,width=400,height=35)

        #button
        self.btn_send = ttk.Button(self.root,text="Send",width=10,font=("times new roman",14,"bold"),bg="black",fg="white",command=self.send)
        self.btn_send.place(x=200,y=520)

        self.btn_clear = ttk.Button(self.root,command=self.clear,text="Clear",width=10,font=("times new roman",14,"bold"),bg="black",fg="white")
        self.btn_clear.place(x=350 ,y=520)

        self.btn_exit = ttk.Button(self.root,text="Exit",width=10,font=("times new roman",14,"bold"),bg="black",fg="white",)
        self.btn_exit.place(x=500,y=520)
    
    def ent_funt(self,event):
        self.btn_send.invoke()
        self.ent.set("")

    def clear(self):
        self.text.delete('1.0',END)
        self.ent.set("")
    
    def send(self):
        user_input = "\t\t"+"You :"+self.entry.get()
        self.text.insert(END, "\n\n"+user_input)

        #if(self.entry.get()==""):
            #self.msg="please type something"
            #self.lbl_msg.config(text=self.msg,fg="black")
            #print(self.lbl_msg)
        #else:
            #self.msg = ""
            #self.lbl_msg.config(text=self.msg,fg="black")

        input_list = ['hi','hey','helo','hello','how are you','whats up']
        output_list = ['helo','good to see you','nice to see you','hello','hi','good to meet you']

        for mess in input_list:
            if self.entry.get() == mess:
                mess_into_text = random.choice(output_list)
                self.text.insert(END,"\n\n"+'Bot :'+mess_into_text)

        richest_person = "top 3 richest person in world are, \n 1 Messi \n 2 Ronaldo \n 3 Noah"
        if self.entry.get() == "richest person" or self.entry.get() == "top richest person":
            self.text.insert(END,'\n\n'+"bot :"+ richest_person  )

if __name__ == "__main__":
    root=Tk()
    obj = chatbot(root)
    root.mainloop()