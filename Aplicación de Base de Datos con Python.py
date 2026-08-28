#Actividad 3: Aplicación de Base de Datos con Python
#Edgar Alejandro Gutierrez Carrillo 
#385655

import oracledb

# Configuracion de la conexion a Oracle
DB_USER = "A385655_SCHEMA_J2DTL"
DB_PASSWORD = "88S5PXQGLQULHGI!JQJ4p3K5J0OV9S"
DB_DSN = "tcps://db.freesql.com:2484/26ai_un3c1"

def get_connection(): #Establecer conexión
    try:
        connection = oracledb.connect(user=DB_USER, password=DB_PASSWORD, dsn=DB_DSN)
        return connection
    except oracledb.Error as e:
        print(f"Error al conectar a la base de datos: {e}")
        return None

#==================================
#CREATE (Insertar un nuevo registro)
def create_job(job_id, job_title, min_salary, max_salary):
    conn = get_connection()                                                                                 #Se usa para establecer la conexión a la base de datos
    if conn:
        try:
            cursor = conn.cursor()                                                                          #Es el mensajero que envía las instrucciones a la base de datos
            sql = "INSERT INTO jobs (job_id, job_title, min_salary, max_salary) VALUES (:1, :2, :3, :4)"    #Orden SQL para insertar un nuevo registro en la tabla jobs
            cursor.execute(sql, (job_id, job_title, min_salary, max_salary))                                #Inserta los valores
            conn.commit()                                                                                   #Guarda los cambios
            print(f"Trabajo '{job_id}' creado exitosamente.")
        except oracledb.Error as e:
            print(f"Error al crear el trabajo: {e}")
        finally:
            cursor.close()                                                                                  #Cierra el cursor
            conn.close()                                                                                    #Cierra la conexión

#=======================================
#READ (Leer registros)
def read_jobs():
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            sql = "SELECT job_id, job_title, min_salary, max_salary FROM jobs"              #Orden SQL para seleccionar todos los registros de la tabla jobs
            cursor.execute(sql)
            rows = cursor.fetchall()                                                        #Orden para obtener todos los registros de la tabla jobs
            
            print("\n--- Lista de JOBS ---")
            for row in rows:                                                                #Ciclo para imprimir cada registro de la tabla jobs
                print(f"ID: {row[0]} | Título: {row[1]} | Min: {row[2]} | Max: {row[3]}")   #Imprime los valores de cada registro con las posiciones de row
            print("--------------------------------\n")
        except oracledb.Error as e:
            print(f"Error al leer los trabajos: {e}")
        finally:                                                                            #Termina el ciclo
            cursor.close()                                                                                           
            conn.close()                                                                                   

#============================================
#UPDATE (Actualizar un registro)
def update_job(job_id, new_title, new_min_salary, new_max_salary):
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            sql = "UPDATE jobs SET job_title = :1, min_salary = :2, max_salary = :3 WHERE job_id = :4"  #Instrucción SQL para actualizar un registro en la tabla jobs
                                                                                                        #y no importa el orden de los valores se usan los marcadores

            cursor.execute(sql, (new_title, new_min_salary, new_max_salary, job_id))                    #Ejecuta la orden SQL para actualizar el registro con los nuevos valores
            conn.commit()
            
            if cursor.rowcount > 0:                                                                     #Si el numero de filas afectadas es mayor a 0 significa que se actualizó el registro
                print(f"Trabajo '{job_id}' actualizado exitosamente.")
            else:
                print(f"No se encontró el trabajo '{job_id}'.")
        except oracledb.Error as e:
            print(f"Error al actualizar el trabajo: {e}")
        finally:
            cursor.close()
            conn.close()


#==========================================
#DELETE (Eliminar un registro)
def delete_job(job_id):
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            sql = "DELETE FROM jobs WHERE job_id = :1"                  #Orden SQL para eliminar un registro de la tabla jobs
            cursor.execute(sql, (job_id,))                              #Ejecuta la orden SQL 
            conn.commit()
            
            if cursor.rowcount > 0:             
                print(f"Trabajo '{job_id}' eliminado exitosamente.")
            else:
                print(f"No se encontró el trabajo '{job_id}'.")
        except oracledb.Error as e:
            print(f"Error al eliminar el trabajo: {e}")
        finally:
            cursor.close()
            conn.close()


#================================================================
# MENU DE PRUEBA
if __name__ == "__main__":
    #Crear un nuevo trabajo (Create)
    create_job("DEV_JAVA", "Java Developer", 4000, 9000)
    
    #Leer los trabajos (Read)
    read_jobs()
    
    #Actualizar el trabajo (Update)
    update_job("DEV_JAVA", "Senior Java Developer", 6000, 12000)
    read_jobs()
    
    #Eliminar el trabajo (Delete)
    delete_job("DEV_JAVA")
    read_jobs() 