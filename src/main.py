import tkinter as tk
from tkinter import messagebox
from directorio import guardar_persona, inicializar_csv

ventana = None
entrada_nombre = None
entrada_numero = None
etiqueta_estado = None


def agregar_persona():
    print("agregar persona")
    global entrada_nombre, entrada_numero, etiqueta_estado, ventana
    nombre = entrada_nombre.get()
    numero = entrada_numero.get()

    if not nombre or not numero:
        messagebox.showerror("Error", "debe capturar ambos datos")
    
    if guardar_persona(nombre, numero):
        etiqueta_estado.config(text=f"agregado {nombre}")
        entrada_nombre.delete(0, tk.END)
        entrada_numero.delete(0, tk.END)
        entrada_nombre.focus()
        ventana.after(5000, lambda: etiqueta_estado.config(text=""))
    else:
        messagebox.showerror("Error", "no se pudo guardar el contacto")



def limpiar_campos():
    print("limpiar campos")
    global entrada_nombre, entrada_numero, etiqueta_estado
    entrada_nombre.delete(0,tk.END)
    entrada_numero.delete(0,tk.END)
    etiqueta_estado.config(text="")
    entrada_nombre.focus()

def construir_interfaz():
    global ventana, entrada_nombre, entrada_numero, etiqueta_estado
    
    ventana = tk.Tk()
    etiqueta_nombre = tk.Label(ventana, text="Nombre:")
    etiqueta_nombre.pack()

    entrada_nombre = tk.Entry(ventana)
    entrada_nombre.pack()

    etiqueta_numero = tk.Label(ventana, text="Numero:")
    etiqueta_numero.pack()

    entrada_numero = tk.Entry(ventana)
    entrada_numero.pack()

    boton_agregar = tk.Button(ventana, text="Agregar persona", command= agregar_persona)
    boton_agregar.pack()

    boton_limpiar = tk.Button(ventana, text="limpiar", command= limpiar_campos)
    boton_limpiar.pack()

    etiqueta_estado = tk.Label(ventana, text="")
    etiqueta_estado.pack()



def main():
    global ventana
    inicializar_csv()
    construir_interfaz()
    ventana.mainloop()




if __name__ == "__main__":
    main()