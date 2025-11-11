""" Project: Algorithm Visualizer 
libraries: Random, Tkinter, pylauncher, PIL


Step1: Using tkinter, create a window and a GUI 
Step2: Generate a random list of 10 elements 
Step3: Display buttons as options to show visual representation of 
different sorting methods: bubble sort, Quick sort and Merge sort
step4: congirure the animations using tkinter widgets
Step 5: create pause and reset buttons

Improvement: better GUI, Animations smooth.. (using time)
"""
from tkinter import *
import random
import time
import winsound
List1=[] #array
Origional_List= []
paused=False
def create_List(): #to generate random list
    global List1, Origional_List
    List1 = [random.randint(1,50)for i in range(10)]
    Origional_List= List1.copy()
    print(List1)
    start_visualization(List1,colors=None)
def reset_(): #to reset the list to initial state
    global List1, Origional_List
    List1=Origional_List.copy()
    start_visualization(List1,colors=None)   

#Algorithms and looping animation logic
def bubble_sort():
    global List1
    for i in range(len(List1) - 1):
        for j in range(len(List1) - i - 1):
            colors = ["#00cec9" if x == j or x == j + 1 else "blue" for x in range(len(List1))]
            start_visualization(List1, colors)
            time.sleep(0.05)
            
            if List1[j] > List1[j + 1]:
                List1[j], List1[j + 1] = List1[j + 1], List1[j]
                start_visualization(List1, colors)
                time.sleep(0.5)
                
        colors = ["blue"] * (len(List1) - i - 1) + ["#2ecc71"] * (i + 1)
        start_visualization(List1, colors)
        time.sleep(0.5)
    start_visualization(List1, ["#2ecc71"] * len(List1))
    winsound.Beep(1000,400)
def merge_sort(List1):#merge sort function
    
    if len(List1)>1:
        mid= len(List1)//2
        left_half= List1[:mid]
        right_half= List1[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        return merge(List1, left_half, right_half)
def merge(List1,left_half,right_half):
    i=j=k=0
    while i<len(left_half) and j<len(right_half):
        if left_half[i]<right_half[j]:
            List1[k]= left_half[i]
            i+=1
        else:
            List1[k]=right_half[j]
            j+=1    
        k+=1
        start_visualization(List1,["green" if x==k else "blue"for x in range(len(List1))])
        App.update_idletasks()
        time.sleep(0.5)
    while i<len(left_half):
        List1[k]= left_half[i]
        i+=1
        k=k+1
        start_visualization(List1,["green" if x==k else "blue"for x in range(len(List1))])
        App.update_idletasks()
        time.sleep(0.5)
    while j<len(right_half):
        List1[k]= right_half[j]
        j+=1
        k=k+1 
        start_visualization(List1,["green" if x==k else "blue"for x in range(len(List1))])
        App.update_idletasks()
        time.sleep(0.5)    
    start_visualization(List1, ["green"] * len(List1))
    winsound.Beep(1000,400)
        
def quick_sort(List1, l=0,h= None):#quick sort function
    if h is None:
        h= len(List1)-1
    if l<h:
        pi= partition(List1, l, h)   
        quick_sort(List1,l,pi-1)
        quick_sort(List1,pi+1,h)
    if l>=h:
        #base case reached
        start_visualization(List1, ["#2ecc71"]*(len(List1)))
        App.update_idletasks()
        time.sleep(0.5)
        

def partition(List1,l,h):
    pivot= List1[h]#last element
    i=l-1
    for j in range(l,h):
        if List1[j]<pivot:
            i+=1
            List1[i],List1[j]=List1[j],List1[i]
            start_visualization(List1,["#2ecc71" if x==j or x==h else "blue"for x in range(len(List1))])
        App.update_idletasks()
        time.sleep(0.5)
    List1[i+1],List1[h]=List1[h],List1[i+1]
    start_visualization(List1,["#2ecc71" if x<=i+1 or x==h else "blue"for x in range(len(List1))])
    App.update_idletasks()
    time.sleep(0.5)
    return i+1    
def start_visualization(List1,colors):
    Canvas.delete("all")#empty the canvas first every time start is clicked
    c_H=550#canvas height
    c_width=900 #canvas width
    R_width=c_width/(len(List1)+1.5) #rectangle width, according to no. of elements 
    offset=50
    spacing=20
    temp=[]
    for i in List1: 
        i=i/max(List1)
        temp.append(i)
    for j,height in enumerate(temp):
        x0= j*R_width +offset +spacing 
        y0= c_H-height*450#top of our rectangle
        x1= (j+1)*R_width+offset 
        y1= c_H# bottom of canvas 
        Canvas.create_rectangle(x0,y0,x1,y1,fill=colors[j] if colors else "blue")#creating retangle for each element
        Canvas.create_text(x0+10,y0, text=str(List1[j]), font=("Arial", 24), fill="#2d3436", anchor=SW)
        App.update_idletasks()#updating our window with visuals 
    
    return

#window
App =Tk()
App.title("Algorithm Visualizer")
App.geometry("1000x700")
App.config(bg="light yellow")
#sheet
Canvas=Canvas(App,width=900,height=550,bg="white",highlightbackground="black",highlightthickness=1,relief="ridge")
Canvas.pack(pady=10)
#place to store buttons
control_frame= Frame(App,bg="light yellow")
control_frame.pack(pady=10)
#butuse_visualization():tons- start, reset
start_button=Button(control_frame,text="Start",command=create_List,fg="white",bg="#4DA6FF")
start_button.pack(side=LEFT,padx=5)
reset_button=Button(control_frame,text="Reset",command=reset_,fg="white",bg="#FF6B6B")
reset_button.pack(side=LEFT,padx=5)

"""
Bubble_button=Button(control_frame,text="Bubble Sort",command=bubble_sort,fg="white",bg="black")
Bubble_button.pack(side=LEFT,padx=5)
merge_button= Button(control_frame,text="Merge Sort",command=lambda:merge_sort(List1),fg="white",bg="black")
merge_button.pack(side=LEFT,padx=5)
quick_button= Button(control_frame,text="Quick Sort",command=lambda:quick_sort(List1),fg="white",bg="black")
quick_button.pack(side=LEFT,padx=5)
"""
sort_choice=StringVar()
sort_choice.set("Bubble Sort") #by default
#dropdown meny or slider
dropdown= OptionMenu(control_frame,sort_choice,"Bubble Sort", "Merge Sort", "Quick Sort")
dropdown.config(fg="white",bg="#1ABC9C",width=12)
dropdown.pack(side=LEFT,padx=5)
def run_sort():
    choice=0
    choice= sort_choice.get()
    if choice=="Bubble Sort":
        bubble_sort()
    elif choice == "Merge Sort":
        merge_sort(List1)
    elif choice== "Quick Sort":
        quick_sort(List1)
        winsound.Beep(1000,400)
sort_button= Button(control_frame,text="Sort",command=run_sort,fg="white",bg="black")
sort_button.pack(side=LEFT, padx=5)
App.mainloop()

