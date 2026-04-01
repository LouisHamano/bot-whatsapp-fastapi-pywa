from database import get_connection

def obtener_carritos():

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT NOMBRE, PRECIO, STOCK, FECH_REG
    FROM carritos
    """

    cursor.execute(query)

    carritos = cursor.fetchall()

    cursor.close()
    conn.close()

    return carritos