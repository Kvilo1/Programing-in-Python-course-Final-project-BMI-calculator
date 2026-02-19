# Importing tkinter and math libraries
import math
import tkinter as app
from tkinter import messagebox

class Bmi_calculator:
    def __init__(obj):
        obj.window = app.Tk()
        # Application window dimensions
        obj.window.geometry("700x700")
        obj.window.minsize(width=200,height=200)
        obj.window.maxsize(width=700,height=700)
        # Application title
        obj.window.title("kalkulator BMI")
        # Background color
        obj.window.config(bg="#f7e5e1")
        
        obj.weight_given = app.StringVar()
        obj.height_given = app.StringVar()
        # Description of what the user must enter, in this case: height
        obj.label1 = app.Label(obj.window,text="Wpisz swój wzrost w centymetrach",font=("Calibiri",20),bg="#f7e5e1")
        obj.label1.pack(pady=27)
        # Creating a single-line text field using Entry widget
        obj.heightEntry = app.Entry(obj.window,textvariable=obj.height_given,width=15,font=("Calibiri",20),bd=3)
        obj.heightEntry.pack(pady=10)
        # Description of what the user must enter, in this case: weight
        obj.label2 = app.Label(obj.window, text="Wpisz swoją wagę w kilogramach", font=("Calibiri", 20),bg="#f7e5e1")
        obj.label2.pack(pady=10)
        # Creating a single-line text field using Entry widget
        obj.weightEntry = app.Entry(obj.window, textvariable=obj.weight_given, width=15, font=("Calibiri", 20),bd=3)
        obj.weightEntry.pack(pady=20)
        # Button: calculate BMI
        obj.button = app.Button(obj.window,text="Oblicz BMI",font=("Calibiri",20),bg="black",fg="white",command=obj.calculate)
        obj.button.pack(padx=30,pady=20)
        # Label displaying the result of the operation
        obj.bmiLabel = app.Label(obj.window,font=("Calibiri",15),bg="#f7e5e1")
        obj.bmiLabel.pack(pady=7)
        # Label displaying the determined BMI
        obj.outcome = app.Label(obj.window,font=("Calibiri",20),text="",height=2,width=35,bg="#f7e5e1")
        obj.outcome.pack(padx=30,pady=5)
        obj.window.mainloop()

    # Function checking if the provided data is correct
    def valid_Number(obj,num):
        if num.count(".") <= 1 and num.replace(".", "").isnumeric():
            return True
        return False

    # Function calculating BMI based on provided data
    def calculate(obj):
        weight = obj.weight_given.get()
        height = obj.height_given.get()
        # Condition when both text fields are empty
        if weight=="" or weight.isspace() or height=="" or height.isspace():
            obj.bmiLabel.config(text="")
            obj.outcome.config(text="pola wysokości oraz wagi nie mogą być puste",bg="black",fg="white",font=("Calibiri",20))
        
        elif obj.valid_Number(weight)==True and obj.valid_Number(height)==True:
            # Converting centimeters to meters
            heightMetre = float(height)/100
            if float(height)>=100 and (weight!=0.0 or weight!=0):
                # Calculating BMI
                bmi = float(round(float(weight)/pow(heightMetre, 2), 2))
                # Displaying the result of the operation
                obj.bmiLabel.config(text=f"BMI = {bmi}")
                # BMI categories
                if bmi<16:
                    obj.outcome.config(text="wygłodzenie",bg="#ff0000",fg="black",font=("Calibiri"))
                elif bmi>=16 and bmi<17:
                    obj.outcome.config(text="wychudzenie", bg="#ff5600", fg="black",font=("Calibiri"))
                elif bmi>=17 and bmi<18.5:
                    obj.outcome.config(text="niedowaga", bg="#ffbc00", fg="black",font=("calibiri"))
                elif bmi>=18.5 and bmi<=25:
                    obj.outcome.config(text="waga prawidłowa", bg="#1fff00", fg="black",font=("Calibiri"))
                elif bmi>=25 and bmi<=30:
                    obj.outcome.config(text="nadwaga", bg="#ffbc00", fg="black",font=("Calibiri"))
                elif bmi>=30 and bmi<35:
                    obj.outcome.config(text="otyłosc stopnia I", bg="#ff5600", fg="black",font=("Calibiri"))
                elif bmi>=35 and bmi<40:
                    obj.outcome.config(text="otyłosc stopnia II", bg="#ff0000", fg="black",font=("Calibiri"))
                elif bmi>40:
                    obj.outcome.config(text="otyłosc stopnia III", bg="#391d1a", fg="white",font=("Calibiri"))
            elif heightMetre==0 or weight==0:
                obj.bmiLabel.config(text="")
                obj.outcome.config(text="waga oraz wysokość nie mogą być równe 0", bg="red", font=("Calibiri", 15))
            else:
                # When the entered height data is less than 100
                obj.bmiLabel.config(text="")
                obj.outcome.config(text="", bg="#f7e5e1")
                messagebox.showinfo(title="błąd",message="Nieprawidłowa waga oraz wysokość")
        else:
            # If the entered data are not numbers
            obj.bmiLabel.config(text="")
            obj.outcome.config(text="można wpisać tylko liczby",bg="red",font=("Calibiri",18))
Bmi_calculator()