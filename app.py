# importando o tkinter

from tkinter import *
from tkinter import ttk 

#cores

cor1 = "#000000" #preto
cor2 = "#ffffff" #branco
cor3 = "#273169" #azul
cor4 = "#918a87" #cinza
cor5 = "#ce4506" #laranja

#criando frames

janela = Tk()
janela.title("Calculadora")
janela.geometry("235x318")
janela.config(bg=cor1)

frame_tela = Frame(janela, width=235, height=50, bg= cor3)
frame_tela.grid(row= 0, column=0)

frame_corpo = Frame(janela, width=235, height=268, )
frame_corpo.grid (row= 1, column=0)

todos_valores = ''

valor_texto= StringVar()

#funcao

def entrar_valores(event):
    
    global todos_valores
    todos_valores = todos_valores + str(event) 
    
    valor_texto.set(todos_valores)

def calcular():
    resultado = eval(todos_valores)
    print(resultado)

    valor_texto.set(resultado)

def limpar_tela():
    todos_valores = ""
    valor_texto.set("") 

#label

app_label = Label(frame_tela, textvariable=valor_texto, width=16, height=2, padx= 7, relief=FLAT, anchor="e", justify=RIGHT,  font=('Ivy 15 bold'), bg=cor3, fg=cor2)
app_label.place(x=0, y=0)

#criando botoes

b_C = Button(frame_corpo,command=limpar_tela, text="C", width= 12, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_C.place(x= 10, y=5)
b_P = Button(frame_corpo, command= lambda: entrar_valores('%'), text="%", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_P.place(x= 110, y=5)
b_D = Button(frame_corpo, command= lambda: entrar_valores('/'), text="/", width= 5, height= 2, bg= cor5, fg= cor2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_D.place(x= 160, y=5)

b_1 = Button(frame_corpo, command= lambda: entrar_valores('1') , text="1", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_1.place(x= 10, y=50)
b_2 = Button(frame_corpo, command= lambda: entrar_valores('2'), text="2", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_2.place(x= 59, y=50)
b_3 = Button(frame_corpo, command= lambda: entrar_valores('3'), text="3", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_3.place(x= 110, y=50)
b_X = Button(frame_corpo, command= lambda: entrar_valores('x'), text="x", width= 5, height= 2, bg= cor5, fg=cor2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_X.place(x= 160, y=50)

b_4 = Button(frame_corpo, command= lambda: entrar_valores('4'), text="4", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_4.place(x= 10, y=95)
b_5 = Button(frame_corpo, command= lambda: entrar_valores('5'), text="5", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_5.place(x= 59, y=95)
b_6 = Button(frame_corpo, command= lambda: entrar_valores('6'), text="6", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_6.place(x= 110, y=95)
b_Menos = Button(frame_corpo, command= lambda: entrar_valores('-'), text="-", width= 5, height= 2, bg= cor5, fg=cor2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_Menos.place(x= 160, y=95)

b_7 = Button(frame_corpo, command= lambda: entrar_valores('7'), text="7", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_7.place(x= 10, y=140)
b_8 = Button(frame_corpo, command= lambda: entrar_valores('8'), text="8", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_8.place(x= 59, y=140)
b_9 = Button(frame_corpo, command= lambda: entrar_valores('9'), text="9", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_9.place(x= 110, y=140)
b_Mais = Button(frame_corpo, command= lambda: entrar_valores('+'), text="+", width= 5, height= 2, bg= cor5, fg=cor2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_Mais.place(x= 160, y=140)

b_0 = Button(frame_corpo, command= lambda: entrar_valores('0'), text="0", width= 12, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_0.place(x= 10, y=185)
b_virgula = Button(frame_corpo, command= lambda: entrar_valores('.'), text=".", width= 5, height= 2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_virgula.place(x= 110, y=185)
b_igual = Button(frame_corpo, command= calcular, text="=", width= 5, height= 2, bg= cor5, fg=cor2, font=('Ivy 8 bold'), relief=RAISED, overrelief=RIDGE)
b_igual.place(x= 160, y=185)

janela.mainloop() 