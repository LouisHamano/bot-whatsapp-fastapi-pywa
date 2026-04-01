from database import get_connection
from model.User import User
from pywa_async import types
from config import TABLE_USER
from config import LOG_FILE
import logging

USER_ID = "USER_ID"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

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

async def register_user_service(user_create: User, msg: types.CallbackButton):
    
    query = f"SELECT * FROM {TABLE_USER} WHERE {USER_ID} = '{user_create.user_id}';"

    usuarioRegistrado = await run_query(query)

    if usuarioRegistrado == None:
        query = f"INSERT INTO users (USER_ID, WABA_ID, PHONE_NUMBER, PHONE_NUMBER_ID, NAME, FECH_REG, FECH_MOD) VALUES ('{user_create.user_id}', '{user_create.waba_id}', '{user_create.phone_number}', '{user_create.phone_number_id}', '{user_create.name}', '{user_create.fech_reg}', '{user_create.fech_mod}');"
    else:
        await msg.reply("Ya estás registrado")
        return

    await run_query(query)
    
    await msg.reply("Usuario registrado con éxito")
    text = f"El Usuario {user_create.name} con número {user_create.phone_number} y ID {user_create.user_id} se registró exitosamente"
    logging.info(text)
    print(text)