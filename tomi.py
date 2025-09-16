#---------------------
#Autor/a: Romero Tomas 
#Fecha: 09/09/25
#Título: MiniApp
#---------------------
from tkinter import *
from tkinter.ttk import *
import math

combo_values=("Mexico", "Argentina", "Brasil", "Uruguay")

window = Tk() 
window.title("Mini App")
window.geometry('400x400')

ingresarNombre_texto = Label(window, text="Nombre:")
ingresarNombre_texto.pack(pady=5)
ingresarNombre_boton = Entry(window)
ingresarNombre_boton.pack()

ingresarEdad_texto = Label(window, text="Edad:")
ingresarEdad_texto.pack(pady=5)
ingresarEdad_boton = Spinbox(window, from_=0, to=100, width=5)
ingresarEdad_boton.pack()

ingresarPais_texto = Label(window, text="Pais:")
ingresarPais_texto.pack(pady=5)
ingresarPais_boton = Combobox(window)
ingresarPais_boton['values'] = combo_values
ingresarPais_boton.pack()

ingresarGenero_texto = Label(window, text="Genero:")
ingresarGenero_texto.pack(pady=5)
ingresarGenero_opcionUno = Radiobutton(window, text="Maculino", value=1)
ingresarGenero_opcionUno.pack()
ingresarGenero_opcionDos = Radiobutton(window, text="Femenino", value=2)
ingresarGenero_opcionDos.pack()
ingresarGenero_opcionTres = Radiobutton(window, text="Otro", value=3)
ingresarGenero_opcionTres.pack()

aceptarTerminosAndCondiciones = Checkbutton(window, text="Acepto los terminos y condiciones")
aceptarTerminosAndCondiciones.pack(pady=5)

enviarFormulario_boton = Button(window, text="Enviar")
enviarFormulario_boton.pack(pady=5)

enviarFormulario_texto = Label(window, text="Complete el formulario y presione enviar")
enviarFormulario_texto.pack(pady=5)


window.mainloop();