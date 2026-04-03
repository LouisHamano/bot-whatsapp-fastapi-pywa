from database import get_connection

async def run_query(query=''):     
    conn = get_connection() # Conectar a la base de datos 
    cursor = conn.cursor()                   # Crear un cursor 
    cursor.execute(query)                    # Ejecutar una consulta 

    if query.upper().startswith('SELECT'): 
        data = cursor.fetchone()             # Traer los resultados de un select 
    else: 
        conn.commit()                        # Hacer efectiva la escritura de datos 
        data = None 
    
    cursor.close()                           # Cerrar el cursor 
    conn.close()                             # Cerrar la conexión 

    return data