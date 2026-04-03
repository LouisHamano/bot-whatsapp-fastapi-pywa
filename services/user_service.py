from model.User import User
from pywa_async import types
from config import TABLE_USER
from config import LOG_FILE
from helpers.query_function import run_query
from state import user_states
import logging

TABLE_ID = "USER_ID"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

async def register_user_service(user_create: User, msg: types.CallbackButton):
    user_id = msg.from_user.wa_id
    
    query = f"SELECT * FROM {TABLE_USER} WHERE {TABLE_ID} = '{user_create.user_id}';"

    usuarioRegistrado = await run_query(query)

    if usuarioRegistrado == None:
        query = f"INSERT INTO users (USER_ID, WABA_ID, PHONE_NUMBER, PHONE_NUMBER_ID, NAME, FECH_REG, FECH_MOD) VALUES ('{user_create.user_id}', '{user_create.waba_id}', '{user_create.phone_number}', '{user_create.phone_number_id}', '{user_create.name}', '{user_create.fech_reg}', '{user_create.fech_mod}');"
        await run_query(query)
        await msg.reply("Usuario registrado con éxito")
        text = f"El Usuario {user_create.name} con número {user_create.phone_number} y ID {user_create.user_id} se registró exitosamente"
    else:
        text = "Ya estás registrado"
        await msg.reply(text)
        
    user_states.clear(user_id)
    logging.info(text)
    print(text)