'''
Creator - Harshit Maurya
Date - 3\ 07\ 2023
Project name - Notebook 
Purpose - text editor
Updated - 5\ 09\ 2023
'''

'''-------------------------------------------'''
# importing required modules
from tkinter import*
from PIL import Image, ImageTk
import tkinter.filedialog as dg
import tkinter.messagebox as msg
import datetime
from tkinter import ttk
import os
from tkinter import colorchooser
from tkinter import font
import time

root=Tk()

wirdth=1000
height=600
root.geometry(f"{wirdth}x{height}")
title="untitled"
root.title(f"{title}-Notebook")
root.wm_iconbitmap("images/notebook_icon.ico")
root.configure(bg="grey")

file=None

# new function
def New(e):
    text.delete(1.0,END)

# additional open function
def Additional_open(e):
    global file
    file=dg.askopenfilename(initialdir="E:\\",defaultextension="*.txt",filetypes=(("Text Document","*.txt"),("Python Files","*.py"),("HTML Files","*.html")))
    if file=="":
        file=None
    else:
        f=open(file,"r")
        text.insert(INSERT,f.read())
        f.close()

# open function
def Open(e):
    global file
    text.delete(1.0,END)
    file=dg.askopenfilename(initialdir="E:\\",defaultextension="*.txt",filetypes=(("Text Document","*.txt"),("Python Files","*.py"),("HTML Files","*.html")))
    if file=="":
        file=None
    else:
        f=open(file,"r")
        text.insert(1.0,f.read())
        f.close()
        basename=os.path.basename(file)
        filename=os.path.splitext(basename)[0]
        root.title(f"{filename}-Notebook")

# save function
def Save(e):
    global file
    saving_text=text.get(1.0,END)
    if saving_text=="\n":
        msg.showinfo("Empty File","You are trying to save empty file which is not possible")
    elif file==None:
        file=dg.asksaveasfilename(initialdir="E:\\",initialfile=f"{title}.txt",defaultextension="*.txt",filetypes=(("Text Document","*.txt"),("Python Files","*.py"),("HTML Files","*.html")))
        if file=="":
            file=None
        else:
            f=open(file,"w")
            f.write(saving_text)
            f.close()

    else:
        f=open(file,"w")
        f.write(saving_text)
        f.close()

# save_as function 
def Save_as(e):
    global file
    saving_text=text.get(1.0,END)
    if saving_text=="\n":
        msg.showinfo("Empty File","You are trying to save empty file which is not possible")
    elif file==None:
        file=dg.asksaveasfilename(initialdir="E:\\",initialfile=f"{title}.txt",defaultextension="*.txt",filetypes=(("Text Document","*.txt"),("Python Files","*.py"),("HTML Files","*.html")))
        if file=="":
            file=None
        else:
            f=open(file,"w")
            f.write(saving_text)
            f.close()

    else:
        f=open(file,"w")
        f.write(saving_text)
        f.close()

# exit function
def Exit(e):
    content=text.get(1.0,END)
    if content=="\n":
        exit()
    else:
        answer=msg.askyesnocancel("Notebook","Do you want to save changes ?")
        if answer:
            Save_as(True)
        else:
            exit()

# cut function
def Cut(e):
    text.event_generate('<<Cut>>')

# copy function
def Copy(e):
    text.event_generate('<<Copy>>')

# paste function
def Paste(e):
    text.event_generate('<<Paste>>')

# delete function
def Delete(e):
    text.delete(1.0,END)

# replace function
def Replace(e):
    global check_var
    global find_value
    global find_entry
    global replace_value
    global replace_entry
    top=Toplevel(text)
    top.wm_iconbitmap("notebook_icon.ico")
    top.geometry("450x200")
    top.maxsize(450,200)
    top.minsize(450,200)
    top.resizable(False,False)
    top.title("")
    
    find_value=StringVar()
    Label(top,text="Find what :").place(y=10,x=5,height=35)
    find_entry=Entry(top,textvariable=find_value,font="sanserif 15")
    find_entry.place(y=10,x=103,width=250,height=35)

    replace_value=StringVar()
    Label(top,text="Replace with :").place(y=60,x=5,height=35)
    replace_entry=Entry(top,textvariable=replace_value,font="sanserif 15")
    replace_entry.place(y=60,x=103,width=250,height=35)

    replace_button=Button(top,text="replace",border=2,command=replaced)
    replace_button.place(y=60,x=360,width=80,height=35)

    cancel_button=Button(top,text="Cancel",border=2)
    cancel_button.place(y=150,x=360,width=80,height=35)

    check_var=IntVar()
    check=Checkbutton(top, text="Match Case", variable=check_var, onvalue=1,offvalue = 0)
    check.place(x=10,y=150)

# replace function variable
check_var=None
find_value=None
find_entry=None
replace_value=None
replace_entry=None
replaced_text=None
# extention of replace function
def replaced():
    global replaced_text
    to_find=find_value.get()
    text_get=text.get(1.0,END)
    to_replace=replace_value.get()
    if check_var.get()==1:
        if to_find in text_get:
            replaced_text=text_get.replace(to_find,to_replace)
            text.delete(1.0,END)
            text.insert(1.0,replaced_text)
        else:
            msg.showinfo("Not found",f"Word {to_find} is not found")
    else:
        l1=[]
        if to_find.isupper():
            l1.append(to_find)
            lower_to_find=to_find.lower()
            l1.append(lower_to_find)
            if l1[0] in text_get or l1[1] in text_get:
                new_text=text_get
                for i in l1:
                    replaced_text=new_text.replace(i,to_replace)
                    new_text=replaced_text
                text.delete(1.0,END)
                text.insert(1.0,new_text)
        if to_find.islower():
            l1.append(to_find)
            upper_to_find=to_find.upper()
            l1.append(upper_to_find)
            if l1[0] in text_get or l1[1] in text_get:
                new_text=text_get
                for i in l1:
                    replaced_text=new_text.replace(i,to_replace)
                    new_text=replaced_text
                text.delete(1.0,END)
                text.insert(1.0,new_text)

# time function variable
date_time= datetime.datetime.now()
# time function
def Time_date(e):
    date=date_time.strftime("%x")
    hour=date_time.strftime("%I")
    minute=date_time.strftime("%M")
    am_pm=date_time.strftime("%p")
    final_time_date=f"{hour}:{minute} {am_pm} {date}"
    text.insert(END,final_time_date)

# font function
def Font(e):
    global family_box_value
    global size_box_value
    global weight_box_value
    global slant_box_value
    global underline_check_value
    global overstrike_check_value

    top=Toplevel(text)
    top.geometry("445x270")
    top.maxsize(445,270)
    top.minsize(445,270)
    top.resizable(False,False)
    top.wm_iconbitmap("images/notebook_icon.ico")
    top.title("")

    underline_check_value=IntVar()
    underline_check=Checkbutton(top, text="Underline", variable=underline_check_value, onvalue=1,offvalue = 0)
    underline_check.grid(row=1,column=1)
    overstrike_check_value=IntVar()
    overstrike_check=Checkbutton(top, text="Overstike", variable=overstrike_check_value, onvalue=1,offvalue = 0)
    overstrike_check.grid(row=2,column=1)

    font_family_tup=font.families()
    family_box_value=StringVar()
    family_box=ttk.Combobox(top,textvariable=family_box_value,width=25,state="readonly")
    family_box["values"]=font_family_tup
    family_box.current(font_family_tup.index("Arial"))
    family_box.grid(column = 1, row =3,padx=5,pady=10)

    size_box_value=IntVar()
    size_box=ttk.Combobox(top,textvariable=size_box_value,width=7,state="readonly")
    size_box["values"]=tuple(range(5,100,2))
    size_box.current(5)
    size_box.grid(column = 2, row =3,padx=5,pady=10)

    weight_box_value=StringVar()
    weight_box=ttk.Combobox(top,textvariable=weight_box_value,width=10,state="readonly")
    weight_tup=("Normal","Bold")
    weight_box["values"]=weight_tup
    weight_box.current(weight_tup.index("Normal"))
    weight_box.grid(column=3,row=3,padx=5,pady=10)
    
    slant_box_value=StringVar()
    slant_box=ttk.Combobox(top,textvariable=slant_box_value,width=10,state="readonly")
    slant_tup=("Roman","Italic")
    slant_box["values"]=slant_tup
    slant_box.current(slant_tup.index("Roman"))
    slant_box.grid(column=4,row=3,padx=5,pady=10)


    Button(top,text="Apply",command=change_font,width="11",height="2").grid(row=4,column=3,pady=120)
    Button(top,text="Cancel",command=top.destroy,width="10",height="2").grid(row=4,column=4,pady=120)
    top.mainloop()

# font function variable
family_box_value=None
size_box_value=None
weight_box_value=None
slant_box_value=None
underline_check_value=None
overstrike_check_value=None
# extention of font function
def change_font():
    global family_box_value
    global size_box_value
    global weight_box_value
    global slant_box_value
    global underline_check_value
    global overstrike_check_value

    family=family_box_value.get()
    size=size_box_value.get()
    weight=(weight_box_value.get()).lower()
    slant=(slant_box_value.get()).lower()
    underline=underline_check_value.get()
    overstrike=overstrike_check_value.get()
    
    if underline==0:
        if overstrike==0:
            text.configure(font=(family,size,weight,slant))
        else:
            text.configure(font=(family,size,weight,slant,"overstrike"))
    else:
        if overstrike==0:
            text.configure(font=(family,size,weight,slant,"underline"))
        else:
            text.configure(font=(family,size,weight,slant,"underline","overstrike"))

# font_color funtion
def Color(e):
    color_chose=colorchooser.askcolor()[1]
    if color_chose!=None:
        with open("color.txt","w") as f:
            f.write(color_chose)
        text.config(fg=color_chose)
    else:
        pass

# color_theme function
def Color_theme(e):
    color_choose=colorchooser.askcolor()[1]
    if color_choose!=None:
        with open("theme.txt","w") as f:
            f.write(color_choose)
        text.configure(bg=color_choose)
    else:
        pass

# change title function
def Change_title(e):
    global title_value
    global top_title
    global title_entry
    global exit_title_button
    top_title=Toplevel(text)
    top_title.geometry("400x200")
    top_title.maxsize(400,200)
    top_title.minsize(400,200)
    top_title.resizable(False,False)
    top_title.wm_iconbitmap("images/notebook_icon.ico")
    top_title.title("")
    title_value=StringVar()

    Label(top_title,text="You have to enter title in entry box in \norder to change window title",font="elephant 15 italic").pack()
    line=Canvas(top_title,bg="black" ,width=400, height=1)
    line.pack()
    line.create_line(5,2 ,70 ,2, fill="black")
    Label(top_title,text="Enter Title",font="ajanta 12 bold").pack()
    title_entry=Entry(top_title,textvariable=title_value,width="20",font="sanserif 15")
    title_entry.pack()


    title_change_button=Button(top_title,text="Apply",command=Title_change,border=2,width="10",height="2")
    title_change_button.pack(side=BOTTOM,anchor='se',pady=5,padx=8)
    top_title.mainloop()

# change title variable
top_title=None
title_value=None
title_entry=None
exit_title_button=None
# extention of change title function
def Title_change():
    global top_title
    global title
    global title_value
    title=title_value.get()
    if len(title)>40:
        msg.showerror("Title", "Title is toooo long.")
    else:
        root.title(f"{title}-Notebook")
    top_title.destroy()

# about notebook function
def About_Notebook(e):
    top=Toplevel(text)
    top.geometry('500x400')
    top.maxsize(500,400)
    top.minsize(500,400)
    top.resizable(False,False)
    top.wm_iconbitmap("images/notebook_icon.ico")
    top.title("")

    image=Image.open("images/notebook_icon.ico")
    image=image.resize((145,145),Image.Resampling.LANCZOS)
    photo=ImageTk.PhotoImage(image)
    Label(top,image=photo).place(y=20,x=5)

    Label(top,text="About Notebook",font="calibri 30 bold").place(x=140,y=40)
    Label(top,text="Creater- Harshit Maurya",font="calibri 10 italic").place(x=270,y=100)

    canv=Canvas(top,width=340,height=1,bg="black")
    canv.place(y=125,x=150)
    canv.create_line(50,20 ,70 ,20)

    Label(top,text="Version- 1.0",font="halvetic 12 bold").place(y=150,x=150)
    Label(top,text="First version of  ' Notebook '  that is Version- 1.0",font="halvetic 9").place(y=180,x=150)
    Label(top,text="was launched in 2023 by Harshit.",font="halvetic 9").place(y=200,x=150)

    top.mainloop()

# select all function
def select_all(e):
    text.tag_add(SEL, "1.0","end-1c")
    text.mark_set(INSERT, "1.0")
    text.see(INSERT)


with open("color.txt","r") as f:
    default_color=f.read()

if default_color=="":
    default_color="black"

with open("theme.txt","r") as f:
    default_theme=f.read()

if default_theme=="":
    default_theme="white"
# text widget with scrollbar
scrollbar=Scrollbar(root)
scrollbar.pack(fill=Y,side=RIGHT)
text=Text(root,yscrollcommand=scrollbar.set,undo=True,fg=default_color,bg=default_theme)
text.focus_set()
text.pack(expand=True,fill=BOTH)
scrollbar.config(command=text.yview)

# status bar
statusbar=Label(root,text="Status Bar",relief=GROOVE,anchor="w",padx=10)
statusbar.pack(side=BOTTOM,fill=BOTH)
text_change=False
def change_word(e):
    global text_change
    if text.edit_modified():
        text_change=True
        word=len(text.get(1.0,"end-1c").split())
        character=len(text.get(1.0,"end-1c").replace(" ","").replace("\n",""))
        line=text.get(1.0,"end-1c").count("\n")
        text_get=len(text.get(1.0,"end-1c"))
        if text_get==0:
            col=0
        else:
            col=int(len(text.get(1.0,"end-1c").split("\n")[-1]))+1
        spaces=text.get(1.0,"end-1c").count(" ")
        statusbar.config(text=f"char: {character}, word: {word}\t\t Ln {line+1}, col {col}   spaces: {spaces}")
    text.edit_modified(False)
text.bind("<<Modified>>",change_word)

# mainmenu
mainmenu=Menu(root)

# new_image
new_image=Image.open("images/_new.jpg")
new_image=new_image.resize((25,25),Image.Resampling.LANCZOS)
new_photo=ImageTk.PhotoImage(new_image)

# additional_open_image
additional_open_image=Image.open("images/_additional_open.png")
additional_open_image=additional_open_image.resize((25,25),Image.Resampling.LANCZOS)
additional_open_photo=ImageTk.PhotoImage(additional_open_image)

# open_image
open_image=Image.open("images/_open.png")
open_image=open_image.resize((25,25),Image.Resampling.LANCZOS)
open_photo=ImageTk.PhotoImage(open_image)

# save_image
save_image=Image.open("images/_save.jpg")
save_image=save_image.resize((25,25),Image.Resampling.LANCZOS)
save_photo=ImageTk.PhotoImage(save_image)

# save_as_image
save_as_image=Image.open("images/_save_as.ico")
save_as_image=save_as_image.resize((25,25),Image.Resampling.LANCZOS)
save_as_photo=ImageTk.PhotoImage(save_as_image)

# exit_image
exit_image=Image.open("images/_exit.png")
exit_image=exit_image.resize((25,25),Image.Resampling.LANCZOS)
exit_photo=ImageTk.PhotoImage(exit_image)

# undo_image
undo_image=Image.open("images/_undo.jpg")
undo_image=undo_image.resize((25,25),Image.Resampling.LANCZOS)
undo_photo=ImageTk.PhotoImage(undo_image)

# redo_image
redo_image=Image.open("images/_redo.jpg")
redo_image=redo_image.resize((25,25),Image.Resampling.LANCZOS)
redo_photo=ImageTk.PhotoImage(redo_image)

# cut_image
cut_image=Image.open("images/_cut.png")
cut_image=cut_image.resize((25,25),Image.Resampling.LANCZOS)
cut_photo=ImageTk.PhotoImage(cut_image)

# copy_image
copy_image=Image.open("images/_copy.jpg")
copy_image=copy_image.resize((25,25),Image.Resampling.LANCZOS)
copy_photo=ImageTk.PhotoImage(copy_image)

# paste_image
paste_image=Image.open("images/_paste.png")
paste_image=paste_image.resize((25,25),Image.Resampling.LANCZOS)
paste_photo=ImageTk.PhotoImage(paste_image)

# delete_image
delete_image=Image.open("images/_delete.png")
delete_image=delete_image.resize((25,25),Image.Resampling.LANCZOS)
delete_photo=ImageTk.PhotoImage(delete_image)

# selectall_image
selectall_image=Image.open("images/_selectall.png")
selectall_image=selectall_image.resize((25,25),Image.Resampling.LANCZOS)
selectall_photo=ImageTk.PhotoImage(selectall_image)

# replace_image
replace_image=Image.open("images/_replace.png")
replace_image=replace_image.resize((25,25),Image.Resampling.LANCZOS)
replace_photo=ImageTk.PhotoImage(replace_image)

# date_time_image
date_time_image=Image.open("images/_date_time.jpg")
date_time_image=date_time_image.resize((25,25),Image.Resampling.LANCZOS)
date_time_photo=ImageTk.PhotoImage(date_time_image)

# font_image
font_image=Image.open("images/_font.png")
font_image=font_image.resize((20,20),Image.Resampling.LANCZOS)
font_photo=ImageTk.PhotoImage(font_image)

# title_image
title_image=Image.open("images/_title.jpg")
title_image=title_image.resize((20,20),Image.Resampling.LANCZOS)
title_photo=ImageTk.PhotoImage(title_image)

# color_image
color_image=Image.open("images/_color.jpg")
color_image=color_image.resize((20,20),Image.Resampling.LANCZOS)
color_photo=ImageTk.PhotoImage(color_image)

# color_theme_image
color_theme_image=Image.open("images/_color_theme.png")
color_theme_image=color_theme_image.resize((20,20),Image.Resampling.LANCZOS)
color_theme_photo=ImageTk.PhotoImage(color_theme_image)

# about_us_image
about_us_image=Image.open("images/_about_us.jpg")
about_us_image=about_us_image.resize((25,25),Image.Resampling.LANCZOS)
about_us_photo=ImageTk.PhotoImage(about_us_image)

# menu1
m1=Menu(mainmenu,tearoff=0)
m1.add_command(label="New",image=new_photo,compound=LEFT,accelerator="Ctrl+N",command=lambda: New(True))
root.bind("<Control-N>",New)
root.bind("<Control-n>",New)
m1.add_command(label="Additional_open",image=additional_open_photo,compound=LEFT,accelerator="F1",command=lambda:Additional_open(True))
root.bind("<F1>",Additional_open)
m1.add_command(label="Open",image=open_photo,compound=LEFT,accelerator="Ctrl+O",command=lambda:Open(True))
root.bind("<Control-O>",Open)
root.bind("<Control-o>",Open)
m1.add_command(label="Save",image=save_photo,compound=LEFT,accelerator="Ctrl+S",command=lambda:Save(True))
root.bind("<Control-S>",Save)
root.bind("<Control-s>",Save)
m1.add_command(label="Save As...",image=save_as_photo,compound=LEFT,command=lambda:Save_as(True))
m1.add_separator()
m1.add_command(label="Exit",image=exit_photo,compound=LEFT,accelerator="Ctrl+Q",command=lambda:Exit(True))
root.bind("<Control-O>",Exit)
root.bind("<Control-q>",Exit)
root.config(menu=mainmenu)
mainmenu.add_cascade(menu=m1,label="File")

# menu2
m2=Menu(mainmenu,tearoff=0)
m2.add_command(label="Undo",image=undo_photo,compound=LEFT,accelerator="Ctrl+Z",command=text.edit_undo)
root.bind("<Control-Z>",text.edit_undo)
root.bind("<Control-z>",text.edit_undo)
m2.add_command(label="Redo",image=redo_photo,compound=LEFT,accelerator="Ctrl+Y",command=text.edit_redo)
root.bind("<Control-Y>",text.edit_redo)
root.bind("<Control-y>",text.edit_redo)
m2.add_separator()
m2.add_command(label="Cut",image=cut_photo,compound=LEFT,accelerator="Ctrl+X",command=lambda:Cut(True))
root.bind("<Control-X>",Cut)
root.bind("<Control-x>",Cut)
m2.add_command(label="Copy",image=copy_photo,compound=LEFT,accelerator="Ctrl+C",command=lambda:Copy(True))
root.bind("<Control-C>",Copy)
root.bind("<Control-c>",Copy)
m2.add_command(label="Paste",image=paste_photo,compound=LEFT,accelerator="Ctrl+V",command=lambda:Paste(True))
root.bind("<Control-P>",Paste)
root.bind("<Control-p>",Paste)
m2.add_command(label="Delete",image=delete_photo,compound=LEFT,accelerator="Alt+D",command=lambda:Delete(True))
root.bind("<Alt-D>",Delete)
root.bind("<Alt-d>",Delete)
m2.add_separator()
m2.add_command(label="select all",image=selectall_photo,compound=LEFT,accelerator="Ctrl+A",command=lambda:select_all(True))
root.bind("<Control-A>",select_all)
root.bind("<Control-a>",select_all)
m2.add_command(label="Replace...",image=replace_photo,compound=LEFT,accelerator="Ctrl+R",command=lambda:Replace(True))
root.bind("<Control-R>",Replace)
root.bind("<Control-r>",Replace)
m2.add_separator()
m2.add_command(label="Time/Date",image=date_time_photo,compound=LEFT,accelerator="F2",command=lambda:Time_date(True))
root.bind("<F2>",Time_date)
root.config(menu=mainmenu)
mainmenu.add_cascade(menu=m2,label="Edit")

# menu3
m3=Menu(mainmenu,tearoff=0)
m3.add_command(label="Font...      ",image=font_photo,compound=LEFT,command=lambda: Font(True))
m3.add_command(label="Color        ",image=color_photo,compound=LEFT,command=lambda: Color(True))
root.config(menu=mainmenu)
mainmenu.add_cascade(menu=m3,label="Format")

# menu4
m4=Menu(mainmenu,tearoff=0)
m4.add_command(label="Color Theme ",image=color_theme_photo,compound=LEFT,command=lambda: Color_theme(True))
root.config(menu=mainmenu)
mainmenu.add_cascade(menu=m4,label="Theme")

# menu5
m5=Menu(mainmenu,tearoff=0)
m5.add_command(label="Change Title",image=title_photo,compound=LEFT,command=lambda: Change_title(True))
root.config(menu=mainmenu)
mainmenu.add_cascade(menu=m5,label="View")

# menu6
m6=Menu(mainmenu,tearoff=0)
m6.add_command(label="About Notebook",image=about_us_photo,compound=LEFT,command=lambda:About_Notebook(True))
root.config(menu=mainmenu)
mainmenu.add_cascade(menu=m6,label="About Us")
######################################################################
#basically the close button function is predefined.You just have to override this
#below code is just overriding the function of close button
def exit_function():
    answer=msg.askyesnocancel("Notebook","Do you want to save changes ?")
    if answer:
        Save_as(True)
    else:
        exit()
    root.destroy()
root.protocol('WM_DELETE_WINDOW',exit_function)
#####################################################################
root.mainloop()