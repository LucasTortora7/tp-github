from tkinter import *
from tkinter import messagebox

root= Tk()
root.title("Mi App")
root.geometry("700x501")
root.resizable(0,0)
root.config(bg="#F59556")

lista_productos = []
producto = StringVar()

def agregar_productos():
    produc = producto.get().strip()
    if not produc:
 ########################### linea 108       
        messagebox.showwarning("Producto vacío", "Ingrese el nombre de un producto.")
        return
   
    lista_productos.append(produc)
    producto.set("")

lista = Listbox(root, width=75, height=16)
lista.place(x=120, y=210)