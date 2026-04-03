import logging
import psycopg2.extras
from database import get_connection
from config import TABLE_CARRITOS
from config import LOG_FILE
from helpers.query_function import run_query
from model import Carts
from pywa_async import types
from state import user_states

TABLE_ID = "ID"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def obtener_carritos():

    conn = get_connection()
    cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

    query = """
    SELECT
        PHONE_NUMBER AS phone_number,
        MARCA AS marca,
        NUM_FAB AS num_fab,
        NOMBRE AS nombre,
        PRECIO AS precio,
        FECH_REG AS fech_reg,
        FECH_MOD AS fech_mod,
        TEXT_LLEGADA AS text_llegada
    FROM carritos
    """

    cursor.execute(query)

    carritos = cursor.fetchall()

    cursor.close()
    conn.close()

    return carritos

async def register_cart_service(carrito_create: Carts, msg: types.CallbackButton):
    user_id = msg.from_user.wa_id

    query = f"INSERT INTO {TABLE_CARRITOS} (PHONE_NUMBER, MARCA, NUM_FAB, NOMBRE, PRECIO, FECH_REG, FECH_MOD, TEXT_LLEGADA, VENDEDOR) VALUES ('{carrito_create.phone_number}', '{carrito_create.marca}', {carrito_create.num_fab}, '{carrito_create.nombre}', {carrito_create.precio}, '{carrito_create.fech_reg}', '{carrito_create.fech_mod}', '{carrito_create.text_llegada}', '{carrito_create.vendedor}');"

    await run_query(query)
    
    await msg.reply("Carrito registrado con éxito ✅")
    text = f"El Carrito {carrito_create.nombre} con número {carrito_create.num_fab} se registró exitosamente"
    user_states.clear(user_id)
    logging.info(text)
    print(text)
    
async def update_cart_service(carrito_update: Carts, msg: types.CallbackButton):
    user_id = msg.from_user.wa_id

    query = f"UPDATE {TABLE_CARRITOS} SET MARCA='{carrito_update.marca}', NUM_FAB={carrito_update.num_fab}, NOMBRE='{carrito_update.nombre}', PRECIO={carrito_update.precio}, FECH_MOD='{carrito_update.fech_mod}', TEXT_LLEGADA='{carrito_update.text_llegada}', VENDEDOR='{carrito_update.vendedor}' WHERE ID={carrito_update.id};"

    await run_query(query)
    
    await msg.reply("Carrito actualizado con éxito ✅")
    text = f"El Carrito {carrito_update.nombre} con número {carrito_update.num_fab} se actualizó exitosamente"
    user_states.clear(user_id)
    logging.info(text)
    print(text)