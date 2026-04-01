import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="db_compras",
        user="postgres",
        password="95700909",
        port="5432"
    )
    
    print("Conexión exitosa a la base de datos")

    conn.close()

except Exception as e:
    print("Error al conectar:", e)