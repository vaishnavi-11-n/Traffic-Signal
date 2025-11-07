import tkinter as tk
#from tkinter import*
import time

v = tk.Tk()
v.title("Traffic Signal")
v.geometry("400x400")
canvas = tk.Canvas(v, width=200, height=670,bg="black")
canvas.pack()

red_light = canvas.create_oval(5,100,200,250, fill ="red")
yellow_light = canvas.create_oval(5,249,200,390, fill ="yellow")
green_light = canvas.create_oval(5,390,200,540, fill ="green")

def change_to_red():
    canvas.itemconfig(red_light, fill='red')
    canvas.itemconfig(yellow_light, fill='grey')
    canvas.itemconfig(green_light, fill='grey')
    v.after(60000, change_to_yellow)

def change_to_yellow():
    canvas.itemconfig(red_light, fill='grey')
    canvas.itemconfig(yellow_light, fill='yellow')
    canvas.itemconfig(green_light, fill='grey')
    v.after(60000,change_to_green)

def change_to_green():
    canvas.itemconfig(red_light, fill='grey')
    canvas.itemconfig(yellow_light, fill='grey')
    canvas.itemconfig(green_light, fill='green')
    v.after(60000, change_to_red)

change_to_red()
v.mainloop()


       
