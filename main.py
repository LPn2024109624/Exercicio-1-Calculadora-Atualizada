import tkinter as tk
import math

#variaveis para as linhas, numero de linhas, colunas, linhas de colunas e simbolos
button_values = [["AC","+/-", "%", "/"],
                 ["7","8","9","*"],
                 ["4","5","6","-"],
                 ["1","2","3","+"],
                 ["0",".","√","="]]

right_symbols = ["*","-","+","=","/"]
top_symbols = ["AC","+/-", "%"]

row_count = len(button_values)
colum_count = len(button_values[0])

#Cores utilizadas para a calculadora
color_light_gray = "#D4D4D2"
color_black = "black"
color_dark_grey = "#505050"
color_orange = "#FF9500"
color_white = "white"

first_value = "0"
second_value = None
operator = None

def clear_values() -> None:
    """
    Docstring for clear_values
    Esta funçao é utilizada para reiniciar os valores e o operador da calculadora
    """
    global first_value, second_value, operator
    first_value = "0"
    second_value= None
    operator = None

def remove_zero_decimal(number:float) -> str:
    """
    Docstring for remove_zero_decimal
    Esta função é utilizado se um número é decimal e
    se é neseccário transformar-lhe em interio.
    Se for divisivel por 1 e tiver resto, o número é decimal
    Caso contrário, significando que é inteiro, é corrigido removendo as suas decimas

    :param number: Numero para verificar
    :type number: float
    :return: string do numero
    :rtype: str
    """
    if number%1 == 0:
        number = int(number)
    return str(number)


def button_clicked(value:str) -> None:
    """
    Docstring for button_clicked
    
    Esta função verifica o valor que foi pressionado, sabendo
    assim a que tipo do operação deve proceder

    :param value: Valor do botão pressionado
    :type value: str
    """
    global first_value,second_value,symbol, top_symbols,right_symbols, operator

    if value in top_symbols:
        if value == "AC":
            label["text"] = "0"
            clear_values()
        elif value == "+/-":
            new_value = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(new_value)
        else:
            new_value = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(new_value)
    
    elif value in right_symbols:
        if value in "/+-*":
            if operator is None:
                first_value = label["text"]
                operator = value
                second_value = "0"
                label["text"] = "0"
            else:
                operator = value
                label["text"] = "0"

        elif value == "=" and operator is not None:
            second_value = label["text"]
            first_value, second_value = float(first_value), float(second_value)
            match operator:
                case "+":
                    result = remove_zero_decimal(first_value + second_value)
                case "-":
                    result = remove_zero_decimal(first_value - second_value)
                case "/":
                    result = remove_zero_decimal(first_value / second_value)
                case "*":
                    result = remove_zero_decimal(first_value * second_value)
            label["text"] = result
            first_value = result
            second_value = "0"
    
    else:
        if value in "1234567890":
            if label["text"] == "0":
                label.config(text=value)
            else:
                label["text"] += value

        elif value == ".":
            if "." not in label["text"]:
                new_value = float(label["text"])
                label["text"] += "."
        else:
            new_value = math.sqrt(float(label["text"]))
            rounded_value = round(new_value,2)
            label["text"] = remove_zero_decimal(rounded_value)


#inicio do layout
window = tk.Tk()
window.title("Calculadora")
window.resizable(False,False)

frame = tk.Frame(window)
label = tk.Label(frame,text="0", font=("Arial", 45),background=color_black,foreground=color_white,anchor="e", width= colum_count)
label.grid(row=0,column=0,columnspan=colum_count,sticky="we")
frame.pack()

for row in range(row_count):
    for collum in range(colum_count):
        value = button_values[row][collum]
        button = tk.Button(frame, text=value, font=("Arial", 30),
                            width=colum_count-1, height=1, command=lambda value=value: button_clicked(value))
        button.grid(row=row+1,column=collum)

        if value in top_symbols:
            button.config(background=color_light_gray)
        elif value in right_symbols:
            button.config(background=color_orange)
        else:
            button.config(background=color_dark_grey, foreground=color_white)


window.mainloop()
