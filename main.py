#libraries
import tkinter

#functions
def button_clicked(event=None):
    user_input = my_entry.get()
    print(user_input)
    my_entry2.focus_set()
#############################################################################
def button_clicked2(event=None):
    user_input2 = my_entry2.get()
    print(user_input2)

#window setting
window = tkinter.Tk()
window.title("BMI Calculator")
window.minsize(width=500, height=400)
window.config(bg="gray")

#labels
my_label1 = tkinter.Label(window, text="BMI Calculator",font=("Times New Roman",30,"normal"))
my_label1.config(fg="dark red")
my_label1.config(bg="gray")
my_label1.place(x=200,y=20,anchor="center")
#############################################################################
my_label2=tkinter.Label(window, text="Please enter your weight(kg):",font=("Arial", 12,"italic"))
my_label2.config(fg="blue")
my_label2.config(bg="gray")
my_label2.place(x=0,y=100)
#############################################################################
my_label3=tkinter.Label(window, text="Please enter your height(m):",font=("Arial", 12,"italic"))
my_label3.config(fg="blue")
my_label3.config(bg="gray")
my_label3.place(x=0,y=200)

#entry
my_entry=tkinter.Entry(width=30)
my_entry.place(x=150,y=130)
my_entry.focus()
my_entry.bind("<Return>",lambda event:my_entry2.focus_set())
#############################################################################
my_entry2 = tkinter.Entry(width=30)
my_entry2.place(x=150,y=230)
my_entry2.bind("<Return>",lambda event: calculate_bmi())

result_label = tkinter.Label(window, text="", font=("Arial", 12,"normal"))
result_label.config(bg="gray",fg="black")
result_label.place(x=100,y=330)
#calcualte function
def calculate_bmi():
    try:
        weight = float(my_entry.get())
        height = float(my_entry2.get())
        bmi=weight/(height**2)
        if bmi < 18.5:
            result_label.config(text="you are weak!")
        elif 18.5<=bmi <25:
            result_label.config(text="you are healthy!")
        elif  25<= bmi <30:
            result_label.config(text="you are fat!")
        elif 30<= bmi <40:
            result_label.config(text="you are obese!")
        elif bmi >= 40:
            result_label.config(text="you are extremely obese!")
    except ValueError:
        result_label.config(text="Please do not leave blank or enter a valid number")
    except ZeroDivisionError:
        result_label.config(text="Please enter a valid number")

#calculate button
my_button=tkinter.Button(window, text="Calculate",font=("Arial", 12,"italic"),command=calculate_bmi)
my_button.config(bg="white",fg="black")
my_button.place(x=150,y=280)







window.mainloop()




