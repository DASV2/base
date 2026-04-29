#Sistema de alquiler de autos
#Programador: Anthony Ojeda
#Modulo Principal
#Fecha: 21/01/2026
#Version:1

import tkinter as tk
from tkinter import PhotoImage, messagebox   # ← agregado messagebox
from Cliente import agregar_cliente_db, modificar_cliente_db, eliminar_cliente_db, obtener_cliente_db
from auto import agregar_auto_db, modificar_auto_db, eliminar_auto_db, obtener_auto_db

def crear_ventana_titulo(titulo):
    ventana_aux=tk.Toplevel()
    ventana_aux.title(titulo)
    ventana_aux.geometry("400x600")
    return ventana_aux


#Método para crear la interfaz para agregar clientes
def agregar_cliente():
    ventana_agregar=crear_ventana_titulo("Agregar Cliente")
    tk.Label(ventana_agregar, text="Cédula:").pack(pady=5)
    entry_cedula=tk.Entry(ventana_agregar)
    entry_cedula.pack(pady=5)

    tk.Label(ventana_agregar, text="Nombres:").pack(pady=5)
    entry_nombres=tk.Entry(ventana_agregar)
    entry_nombres.pack(pady=5)

    tk.Label(ventana_agregar, text="Apellidos:").pack(pady=5)
    entry_apellidos=tk.Entry(ventana_agregar)
    entry_apellidos.pack(pady=5)

    tk.Label(ventana_agregar, text="Sexo:").pack(pady=5)
    entry_sexo=tk.Entry(ventana_agregar)
    entry_sexo.pack(pady=5)

    tk.Label(ventana_agregar, text="Dirección:").pack(pady=5)
    entry_direccion=tk.Entry(ventana_agregar)
    entry_direccion.pack(pady=5)

    tk.Label(ventana_agregar, text="Teléfono:").pack(pady=5)
    entry_telefono=tk.Entry(ventana_agregar)
    entry_telefono.pack(pady=5)

    tk.Label(ventana_agregar, text="Correo:").pack(pady=5)
    entry_correo=tk.Entry(ventana_agregar)
    entry_correo.pack(pady=5)

    tk.Label(ventana_agregar, text="Fecha de nacimiento:").pack(pady=5)
    entry_fecha_nac=tk.Entry(ventana_agregar)
    entry_fecha_nac.pack(pady=5)
    
    tk.Button(ventana_agregar, text="Guardar", command=lambda:
        guardar_datos("Agregar", entry_cedula.get(),entry_nombres.get(),
                      entry_apellidos.get(),entry_sexo.get(),entry_direccion.get(),
                      entry_telefono.get(),entry_correo.get(),entry_fecha_nac.get())
    ).pack(pady=10)


#Método para crear la interfaz para modificar clientes
def modificar_cliente():
    ventana_modificar=crear_ventana_titulo("Modificar Cliente")
    tk.Label(ventana_modificar, text="ID del cliente:").pack(pady=5)
    entry_id=tk.Entry(ventana_modificar)
    entry_id.pack(pady=5)

    tk.Label(ventana_modificar, text="Cédula:").pack(pady=5)
    entry_cedula=tk.Entry(ventana_modificar)
    entry_cedula.pack(pady=5)

    tk.Label(ventana_modificar, text="Nombres:").pack(pady=5)
    entry_nombres=tk.Entry(ventana_modificar)
    entry_nombres.pack(pady=5)

    tk.Label(ventana_modificar, text="Apellidos:").pack(pady=5)
    entry_apellidos=tk.Entry(ventana_modificar)
    entry_apellidos.pack(pady=5)

    tk.Label(ventana_modificar, text="Sexo:").pack(pady=5)
    entry_sexo=tk.Entry(ventana_modificar)
    entry_sexo.pack(pady=5)

    tk.Label(ventana_modificar, text="Dirección:").pack(pady=5)
    entry_direccion=tk.Entry(ventana_modificar)
    entry_direccion.pack(pady=5)

    tk.Label(ventana_modificar, text="Teléfono:").pack(pady=5)
    entry_telefono=tk.Entry(ventana_modificar)
    entry_telefono.pack(pady=5)

    tk.Label(ventana_modificar, text="Correo:").pack(pady=5)
    entry_correo=tk.Entry(ventana_modificar)
    entry_correo.pack(pady=5)

    tk.Label(ventana_modificar, text="Fecha de nacimiento:").pack(pady=5)
    entry_fecha_nac=tk.Entry(ventana_modificar)
    entry_fecha_nac.pack(pady=5)
    
    tk.Button(ventana_modificar, text="Guardar", command=lambda:
        guardar_datos("Modificar",entry_cedula.get(),entry_nombres.get(),
                      entry_apellidos.get(),entry_sexo.get(),entry_direccion.get(),
                      entry_telefono.get(),entry_correo.get(),entry_fecha_nac.get(), entry_id.get())
    ).pack(pady=10)

#Método para cargar datos del cliente
    def cargar_datos_cli():
        id_cliente=entry_id.get()
        if id_cliente:
            cliente=obtener_cliente_db(id_cliente)
            if cliente:
                entry_cedula.delete(0,tk.END)
                entry_cedula.insert(0,cliente[1])

                entry_nombres.delete(0,tk.END)
                entry_nombres.insert(0,cliente[2])

                entry_apellidos.delete(0,tk.END)
                entry_apellidos.insert(0,cliente[3])

                entry_sexo.delete(0,tk.END)
                entry_sexo.insert(0,cliente[4])

                entry_direccion.delete(0,tk.END)
                entry_direccion.insert(0,cliente[5])

                entry_telefono.delete(0,tk.END)
                entry_telefono.insert(0,cliente[6])

                entry_correo.delete(0,tk.END)
                entry_correo.insert(0,cliente[7])

                entry_fecha_nac.delete(0,tk.END)
                entry_fecha_nac.insert(0,cliente[8])
            else:
                messagebox.showerror("Error", "Cliente no encontrado")
        else:
            messagebox.showwarning("Atención", "Ingrese un ID")


#Botón buscar
    tk.Button(ventana_modificar, text="Buscar", command=cargar_datos_cli).pack(pady=5)

#Método para crear la interfaz de eliminar clientes
def eliminar_cliente():
    ventana_agregar=crear_ventana_titulo("Eliminar Cliente")
    tk.Label(ventana_agregar, text="ID del cliente que desea borrar:").pack(pady=5)
    entry_id=tk.Entry(ventana_agregar)
    entry_id.pack(pady=5)

    tk.Button(ventana_agregar, text="Guardar", command=lambda:
        eliminar_datos("Eliminar",entry_id.get())).pack(pady=10)

def guardar_datos(accion, cedula=None, nombres=None, apellidos=None, sexo=None, 
                  direccion=None, telefono=None, correo=None, fecha_nac=None, id=None):

    if fecha_nac and "/" in fecha_nac:
        try:
            dia, mes, anio = fecha_nac.split("/")
            fecha_nac = f"{anio}-{mes}-{dia}"
        except:
            messagebox.showerror("Error", "Formato de fecha incorrecto. Use DD/MM/AAAA")
            return

    if accion == "Agregar":
        if cedula and nombres and apellidos and sexo and direccion and telefono and correo and fecha_nac:
            agregar_cliente_db(cedula, nombres, apellidos, sexo, direccion, telefono, correo, fecha_nac)
            messagebox.showinfo("Éxito", "Cliente agregado correctamente")
        else:
            messagebox.showinfo("Error", "Faltan datos para agregar un cliente")

    elif accion == "Modificar":
        if id and id.strip() != "":
            modificar_cliente_db(cedula, nombres, apellidos, sexo, direccion, telefono, correo, fecha_nac, id)
            messagebox.showinfo("Éxito", "Cliente modificado correctamente")
        else:
            messagebox.showerror("Error", "Debe ingresar el ID del cliente para modificar")

def eliminar_datos(accion, id=None):
    if accion == "Eliminar":
        if id:
            eliminar_cliente_db(id)
            messagebox.showinfo("Éxito", "Cliente eliminado")
        else:
            messagebox.showinfo("Error", "No existe cliente")





























































#Método para crear la interfaz para agregar autos
def agregar_auto():
    ventana_agregar=crear_ventana_titulo("Agregar Auto")
    tk.Label(ventana_agregar, text="Matrícula:").pack(pady=5)
    entry_matrícula=tk.Entry(ventana_agregar)
    entry_matrícula.pack(pady=5)

    tk.Label(ventana_agregar, text="Descripción:").pack(pady=5)
    entry_descripción=tk.Entry(ventana_agregar)
    entry_descripción.pack(pady=5)

    tk.Label(ventana_agregar, text="Marca:").pack(pady=5)
    entry_marca=tk.Entry(ventana_agregar)
    entry_marca.pack(pady=5)

    tk.Label(ventana_agregar, text="Tipo:").pack(pady=5)
    entry_tipo=tk.Entry(ventana_agregar)
    entry_tipo.pack(pady=5)

    tk.Label(ventana_agregar, text="Modelo:").pack(pady=5)
    entry_modelo=tk.Entry(ventana_agregar)
    entry_modelo.pack(pady=5)

    tk.Label(ventana_agregar, text="Color 1:").pack(pady=5)
    entry_color1=tk.Entry(ventana_agregar)
    entry_color1.pack(pady=5)

    tk.Label(ventana_agregar, text="Color 2:").pack(pady=5)
    entry_color2=tk.Entry(ventana_agregar)
    entry_color2.pack(pady=5)

    tk.Label(ventana_agregar, text="Nro de pasajeros:").pack(pady=5)
    entry_nro_pas=tk.Entry(ventana_agregar)
    entry_nro_pas.pack(pady=5)

    tk.Label(ventana_agregar, text="Año de fabricación:").pack(pady=5)
    entry_a=tk.Entry(ventana_agregar)
    entry_a.pack(pady=5)

    tk.Label(ventana_agregar, text="Combustible:").pack(pady=5)
    entry_comb=tk.Entry(ventana_agregar)
    entry_comb.pack(pady=5)
    
    tk.Button(ventana_agregar, text="Guardar", command=lambda:
        guardar_datos("Agregar",entry_matrícula.get(),entry_descripción.get(),
                      entry_marca.get(),entry_tipo.get(),entry_modelo.get(),
                      entry_color1.get(),entry_color2.get(),entry_nro_pas.get(),
                      entry_a.get(), entry_comb.get())).pack(pady=10)


#Método para crear la interfaz para modificar clientes
def modificar_auto():
    ventana_modificar=crear_ventana_titulo("Modificar Cliente")
    tk.Label(ventana_modificar, text="ID del auto:").pack(pady=5)
    entry_id=tk.Entry(ventana_modificar)
    entry_id.pack(pady=5)

    tk.Label(ventana_modificar, text="Matrícula:").pack(pady=5)
    entry_cedula=tk.Entry(ventana_modificar)
    entry_cedula.pack(pady=5)

    tk.Label(ventana_modificar, text="Nombres:").pack(pady=5)
    entry_nombres=tk.Entry(ventana_modificar)
    entry_nombres.pack(pady=5)

    tk.Label(ventana_modificar, text="Apellidos:").pack(pady=5)
    entry_apellidos=tk.Entry(ventana_modificar)
    entry_apellidos.pack(pady=5)

    tk.Label(ventana_modificar, text="Sexo:").pack(pady=5)
    entry_sexo=tk.Entry(ventana_modificar)
    entry_sexo.pack(pady=5)

    tk.Label(ventana_modificar, text="Dirección:").pack(pady=5)
    entry_direccion=tk.Entry(ventana_modificar)
    entry_direccion.pack(pady=5)

    tk.Label(ventana_modificar, text="Teléfono:").pack(pady=5)
    entry_telefono=tk.Entry(ventana_modificar)
    entry_telefono.pack(pady=5)

    tk.Label(ventana_modificar, text="Correo:").pack(pady=5)
    entry_correo=tk.Entry(ventana_modificar)
    entry_correo.pack(pady=5)

    tk.Label(ventana_modificar, text="Fecha de nacimiento:").pack(pady=5)
    entry_fecha_nac=tk.Entry(ventana_modificar)
    entry_fecha_nac.pack(pady=5)
    
    tk.Button(ventana_modificar, text="Guardar", command=lambda:
        guardar_datos("Modificar",entry_cedula.get(),entry_nombres.get(),
                      entry_apellidos.get(),entry_sexo.get(),entry_direccion.get(),
                      entry_telefono.get(),entry_correo.get(),entry_fecha_nac.get(), entry_id.get())
    ).pack(pady=10)

#Método para cargar datos del cliente
    def cargar_datos_auto():
        id_auto=entry_id.get()
        if id_auto:
            cliente=obtener_auto_db(id)
            if cliente:
                entry_cedula.delete(0,tk.END)
                entry_cedula.insert(0,cliente[1])

                entry_nombres.delete(0,tk.END)
                entry_nombres.insert(0,cliente[2])

                entry_apellidos.delete(0,tk.END)
                entry_apellidos.insert(0,cliente[3])

                entry_sexo.delete(0,tk.END)
                entry_sexo.insert(0,cliente[4])

                entry_direccion.delete(0,tk.END)
                entry_direccion.insert(0,cliente[5])

                entry_telefono.delete(0,tk.END)
                entry_telefono.insert(0,cliente[6])

                entry_correo.delete(0,tk.END)
                entry_correo.insert(0,cliente[7])

                entry_fecha_nac.delete(0,tk.END)
                entry_fecha_nac.insert(0,cliente[8])
            else:
                messagebox.showerror("Error", "Cliente no encontrado")
        else:
            messagebox.showwarning("Atención", "Ingrese un ID")


#Botón buscar
    tk.Button(ventana_modificar, text="Buscar", command=cargar_datos_auto).pack(pady=5)

#Método para crear la interfaz de eliminar clientes
def eliminar_cliente():
    ventana_agregar=crear_ventana_titulo("Eliminar Cliente")
    tk.Label(ventana_agregar, text="ID del cliente que desea borrar:").pack(pady=5)
    entry_id=tk.Entry(ventana_agregar)
    entry_id.pack(pady=5)

    tk.Button(ventana_agregar, text="Guardar", command=lambda:
        eliminar_datos("Eliminar",entry_id.get())).pack(pady=10)

def guardar_datos(accion, cedula=None, nombres=None, apellidos=None, sexo=None, 
                  direccion=None, telefono=None, correo=None, fecha_nac=None, id=None):

    if fecha_nac and "/" in fecha_nac:
        try:
            dia, mes, anio = fecha_nac.split("/")
            fecha_nac = f"{anio}-{mes}-{dia}"
        except:
            messagebox.showerror("Error", "Formato de fecha incorrecto. Use DD/MM/AAAA")
            return

    if accion == "Agregar":
        if cedula and nombres and apellidos and sexo and direccion and telefono and correo and fecha_nac:
            agregar_cliente_db(cedula, nombres, apellidos, sexo, direccion, telefono, correo, fecha_nac)
            messagebox.showinfo("Éxito", "Cliente agregado correctamente")
        else:
            messagebox.showinfo("Error", "Faltan datos para agregar un cliente")

    elif accion == "Modificar":
        if id and id.strip() != "":
            modificar_cliente_db(cedula, nombres, apellidos, sexo, direccion, telefono, correo, fecha_nac, id)
            messagebox.showinfo("Éxito", "Cliente modificado correctamente")
        else:
            messagebox.showerror("Error", "Debe ingresar el ID del cliente para modificar")

def eliminar_datos(accion, id=None):
    if accion == "Eliminar":
        if id:
            eliminar_cliente_db(id)
            messagebox.showinfo("Éxito", "Cliente eliminado")
        else:
            messagebox.showinfo("Error", "No existe cliente")
























































def salir():
    ventana.destroy()



#Crear ventana principal
ventana = tk.Tk()
ventana.geometry("1180x710")
ventana.title("Sistema de Alquiler de Autos")


#Incluir fondo y logo
background_image = PhotoImage(file="LogyFond.jpg") #Incluir la ruta de la imagen de fondo
background_label = tk.Label(ventana, image=background_image)
background_label.place(relwidth=1, width=1)


#Crear el menú principal
menu_principal = tk.Menu(ventana)
ventana.config(menu=menu_principal)


#crear el menu clientes
menu_clientes = tk.Menu(menu_principal, tearoff=0)
menu_clientes.add_command(label="Agregar", font=("Arial", 10),command=agregar_cliente)
menu_clientes.add_command(label="Modificar", font=("Arial", 10),command=modificar_cliente)
menu_clientes.add_command(label="Eliminar", font=("Arial", 10),command=eliminar_cliente)
menu_clientes.add_command(label="Consultar", font=("Arial", 10),command="consultar_cliente")
menu_principal.add_cascade(label="Clientes", menu=menu_clientes)


#crear el menu autos
menu_autos = tk.Menu(menu_principal, tearoff=0)
menu_autos.add_command(label="Agregar", font=("Arial", 10),command=agregar_auto)
menu_autos.add_command(label="Modificar", font=("Arial", 10),command="modificar_auto")
menu_autos.add_command(label="Eliminar", font=("Arial", 10),command="eliminar_auto")
menu_autos.add_command(label="Consultar", font=("Arial", 10),command="consultar_auto")
menu_principal.add_cascade(label="Autos", menu=menu_autos)


#crear el menu alquileres
menu_alquileres = tk.Menu(menu_principal, tearoff=0)
menu_alquileres.add_command(label="Agregar", font=("Arial", 10),command="agregar_auto")
menu_alquileres.add_command(label="Modificar", font=("Arial", 10),command="modificar_auto")
menu_alquileres.add_command(label="Eliminar", font=("Arial", 10),command="eliminar_auto")
menu_alquileres.add_command(label="Consultar", font=("Arial", 10),command="consultar_auto") 
menu_principal.add_cascade(label="Alquileres", menu=menu_alquileres)


#crear el menu ayuda
menu_ayuda = tk.Menu(menu_principal, tearoff=0)
menu_ayuda.add_command(label="Documentacion", font=("Arial", 10),command="documentacion")
menu_ayuda.add_command(label="Tutorial", font=("Arial", 10),command="tutorial")
menu_ayuda.add_command(label="Licencia", font=("Arial", 10),command="licencia")
menu_ayuda.add_command(label="Guia online", font=("Arial", 10),command="guia_online")
menu_ayuda.add_command(label="Registro de Usuarios", font=("Arial", 10),command="registro_de_usuarios")
menu_principal.add_cascade(label="Ayuda", menu=menu_ayuda)


#crear la opcion de salir del menu
menu_principal.add_command(label="Salir", command=salir)
ventana.config(menu=menu_principal) 


#Iniciar el bucle principal de la ventana
ventana.mainloop()
