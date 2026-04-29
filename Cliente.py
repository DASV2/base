#Módulo para realizar Crud de clientes
#Fecha: 6/04/2026

import mysql.connector

#Método para la conección con la base de datos

import pymysql

def conectar_con_base_datos():
    return pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="1234",
        database="rentacar",
        port=3306
    )

#Método para agragar cliente en la base de datos
def agregar_cliente_db(cedula, nombres, apellidos, sexo, direccion, telefono, correo, fecha_nac):
    conexion=conectar_con_base_datos()
    cursor=conexion.cursor()
    query="insert into cliente (ced_cliente ,nom_cliente ,ape_cliente , sex_cliente , dir_cliente , tel_cliente , cor_cliente,fec_nac_client) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)"
    cursor.execute(query,(cedula, nombres, apellidos, sexo, direccion, telefono, correo, fecha_nac))
    conexion.commit()
    cursor.close()
    conexion.close()

def obtener_cliente_db(id):
    conexion=conectar_con_base_datos()
    cursor=conexion.cursor()
    query="select * from cliente where id_cliente=%s"
    cursor.execute(query,(id,))
    cliente=cursor.fetchone()
    cursor.close()
    conexion.close()
    return cliente

def modificar_cliente_db(cedula, nombres, apellidos, sexo, direccion, telefono, correo, fecha_nac, id):
    conexion=conectar_con_base_datos()
    cursor=conexion.cursor()
    query="update cliente set ced_cliente=%s ,nom_cliente=%s  ,ape_cliente=%s  , sex_cliente=%s  , dir_cliente=%s  , tel_cliente=%s  , cor_cliente=%s ,fec_nac_client=%s WHERE id_cliente=%s"
    cursor.execute(query,(cedula, nombres, apellidos, sexo, direccion, telefono, correo, fecha_nac, id))
    conexion.commit()
    cursor.close()
    conexion.close()



def eliminar_cliente_db(id):
    conexion=conectar_con_base_datos()
    try: 
        cursor=conexion.cursor()
        query="delete from cliente WHERE id_cliente=%s"
        cursor.execute(query,(id,))
        conexion.commit()
        if cursor.rowcount > 0:
            print("El cliente fue eliminado correctamente")
        else:
            print(f"No se encontró ningún cliente con ese ID{id}.")
    except Exception as e:
        print("Error al eliminar los datos: {e}")
    finally:
        cursor.close()
        conexion.close()