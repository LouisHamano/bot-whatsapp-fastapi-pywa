import asyncio

from config import *
from handlers.cart import listar_carritos
from handlers.user import register_user_handler
from handlers.cart import register_cart_handler
from helpers.response_ia import response_ia
from pywa_async import WhatsApp, filters, types
from fastapi import FastAPI
from model.User import User
from model.Carts import Carts
from datetime import datetime
import json
from state import user_states

from pywa_async.types import SectionList, Section, SectionRow

app = FastAPI()

wa = WhatsApp(
    phone_id=PHONE_NUMBER_ID,
    token=ACCESS_TOKEN,
    server=app,
    verify_token=VERIFY_TOKEN,
    app_secret=APP_SECRET
)

# @wa.on_message(filters.matches("Hola", "Hi")) 
# async def hello(client: WhatsApp, msg: types.Message):
#     await msg.react("👋")
#     await msg.reply_text(
#         text="Elige una opción:",
#         buttons=SectionList(
#             button_title="Ver opciones",
#             sections=[
#                 Section(
#                     title="Opciones",
#                     rows=[
#                         SectionRow(title="Registrarme", callback_data="register_user",),
#                         SectionRow(title="Registrar Carrito", callback_data="register_cart"),
#                         SectionRow(title="Mis carritos", callback_data="get_carts"),
#                         SectionRow(title="Otra opción", callback_data="other"),
#                     ]
#                 )
#             ]
#         )
#     )

@wa.on_message(filters.matches("Hola", "Hi")) 
async def hello(client: WhatsApp, msg: types.Message):
    await msg.react("👋")
    await msg.reply_text(
        text=f"Hola {msg.from_user.name}!"
        + "\n Soy tu chatbot 🤖 para la venta de carritos"
        + "\n ↓ Ingresa una opción ↓",
        buttons=[ # Add buttons to the reply
            types.Button(title="👉Registrarme 👤", callback_data="register_user"),
            types.Button(title="👉Registrar Carrito 🚘", callback_data="register_cart"),
            types.Button(title="👉Ver mis carritos 🏎️🚙", callback_data="get_carts"),
        ]
    )
    
    # Use the `wait_for_reply` listener to wait for a reply from the user
    # reply_msg = await msg.reply("What's your age?")
    # response = await reply_msg.wait_for_reply(filters=filters.text)
    # age = response.text
    # await msg.reply_text(f"Your age is {age}.")
    
    # intentamos editar
    await asyncio.sleep(5)
    print("Intentando editar mensaje...")

    print("Mensaje editado, botones eliminados.")
    
# user_states = {}

@wa.on_callback_button(filters.matches("register_user"))
async def register_user(client: WhatsApp, callback: types.CallbackButton):
    user_id = callback.from_user.wa_id # Celular

    # Si tiene algo se bloquea
    if user_states.get(user_id):
        await callback.reply_text("⚠️ Ya elegiste una opción. Termina ese proceso primero.")
        return

    user_states.set(user_id, "register_user")

    await callback.reply_text("Registrándote...")

    user = User(
        user_id=callback.reply_to_message.from_user_id,
        waba_id=callback.waba_id,
        phone_number=callback.from_user.wa_id,
        phone_number_id=callback.metadata.phone_number_id,
        name=callback.from_user.name,
        fech_reg=f"{datetime.now()}",
        fech_mod=f"{datetime.now()}"
    )

    await register_user_handler(client, callback, user)
    
@wa.on_callback_button(filters.matches("register_cart"))
async def register_cart(client: WhatsApp, callback: types.CallbackButton):
    print("Iniciando registro de carrito...")
    user_id = callback.from_user.wa_id # Celular

    # Si tiene algo se bloquea
    if user_states.get(user_id):
        await callback.reply_text("⚠️ Ya elegiste una opción. Termina ese proceso primero 2.")
        return

    user_states.set(user_id, "register_cart")
    
    reply_msg = await callback.reply("↓ Ingresa el texto completo ↓")
    response_user = await reply_msg.wait_for_reply(filters=filters.text)
    text_response_user = response_user.text
    reply_msg = await callback.reply("Por favor, espera mientras el asistente de IA 🤖 está procesando tu información...")
        
    texto_prueba = text_response_user
     
    prompt_optimizado = f"""
        Extrae los datos y responde SOLO en JSON válido.

        Formato exacto:
        {{
        "id": int,
        "marca": string,
        "num_fab": string,
        "nombre": string,
        "precio": float,
        "text_llegada": string,
        "vendedor": string,
        "fech_reg": string,
        "fech_mod": string
        }}

        Reglas:
        - NO agregues texto extra
        - NO expliques nada
        - NO uses formato tipo Python
        - Responde SOLO JSON válido
        - vendedor siempre ""
        - Si falta un dato usa null o ""
        - num_fab siempre es numérico, si no es numérico pon ""

        Texto:
        {texto_prueba}
    """
        
    print(prompt_optimizado)
    
    response_ia_cart = await response_ia(prompt_optimizado)
    await callback.reply_text(f"{response_ia_cart}")
    
    try:
        data = json.loads(response_ia_cart)
    except json.JSONDecodeError:
        print("Error: IA devolvió formato inválido")
        return
    
    print(data)
    
    
    cart = Carts(
        id=0, 
        phone_number=user_id, 
        marca=data.get("marca", ""),
        num_fab=data.get("num_fab", ""),
        nombre=data.get("nombre", ""),
        precio=data.get("precio", 0.0),
        fech_reg=f"{datetime.now()}",
        fech_mod=f"{datetime.now()}",
        text_llegada=data.get("text_llegada", ""),
        vendedor=data.get("vendedor", "")
    )
    
    await callback.reply_text(f"{cart}")   
    
    validaciones = {
        "marca": lambda x: isinstance(x, str) and x.strip() != "",
        "num_fab": lambda x: isinstance(x, str) and x.strip() != "",
        "nombre": lambda x: isinstance(x, str) and x.strip() != "",
        "precio": lambda x: isinstance(x, (int, float)) and x > 0,
        "text_llegada": lambda x: isinstance(x, str) and x.strip() != "",
        "vendedor": lambda x: isinstance(x, str) and x.strip() != "",
    }
    
    faltantes = [
        campo for campo, regla in validaciones.items()
        if not regla(data.get(campo))
    ]
    
    print(f"Campos faltantes o inválidos: {faltantes}")
    
    for campo in faltantes:
        if campo == "nombre":
            print("→ Pedimos nombre del carrito al usuario")
            reply_msg = await callback.reply("👉 Ingresa el nombre del carrito:")
            response = await reply_msg.wait_for_reply(filters=filters.text)
            nombre = response.text
            cart.nombre = nombre
            
        elif campo == "marca":
            print("→ Aquí pides marca al usuario")
            reply_msg = await callback.reply("👉 Ingresa la marca:")
            response = await reply_msg.wait_for_reply(filters=filters.text)
            marca = response.text
            cart.marca = marca

        elif campo == "num_fab":
            print("→ Pedimos número de fabricación al usuario")
            reply_msg = await callback.reply("👉 Ingresa el número de fabricación:")
            response = await reply_msg.wait_for_reply(filters=filters.text)
            num_fab = response.text
            cart.num_fab = num_fab        
        
        elif campo == "precio":
            print("→ Pedimos precio del carrito al usuario")
            reply_msg = await callback.reply("👉 Ingresa el precio del carrito en soles:")
            response = await reply_msg.wait_for_reply(filters=filters.text)
            precio = response.text
            cart.precio = float(precio)
            
        elif campo == "text_llegada":
            print("→ Pedimos texto de llegada al usuario")
            reply_msg = await callback.reply("👉 Ingresa en cuanto tiempo llega el carrito:")
            response = await reply_msg.wait_for_reply(filters=filters.text)
            text_llegada = response.text
            cart.text_llegada = text_llegada
            
        elif campo == "vendedor":
            print("→ Aquí asignas vendedor manual")
            await callback.reply_text(
                text=f"Selecciona el vendedor",
                buttons=[ # Add buttons to the reply
                    types.Button(title="Nick", callback_data="set_vendedor_nick"),
                    types.Button(title="Mike", callback_data="set_vendedor_mike"),
                    types.Button(title="Luis", callback_data="set_vendedor_luis"),
                ]
            )
            
    print("Llegamos al final y saltamos su aun falta vendedor")
    await register_cart_handler(client, callback, cart)
    user_states.clear(user_id)
      
# FIXME: Falta Update para asignar al vendedor
@wa.on_callback_button(filters.matches("set_vendedor_nick"))
async def set_vendedor_nick(client: WhatsApp, callback: types.CallbackButton):
    user_id = callback.from_user.wa_id
    user_states.set(user_id, "vendedor_nick")
    print("Vendedor Nick asignado manualmente")
    print(f"Estados actuales de: {user_id} {user_states.get(user_id)}")
    
@wa.on_callback_button(filters.matches("set_vendedor_mike"))
async def set_vendedor_mike(client: WhatsApp, callback: types.CallbackButton):
    user_id = callback.from_user.wa_id
    user_states.set(user_id, "vendedor_mike")
    print("Vendedor Mike asignado manualmente")
    print(f"Estados actuales de: {user_id} {user_states.get(user_id)}")

@wa.on_callback_button(filters.matches("set_vendedor_luis"))
async def set_vendedor_luis(client: WhatsApp, callback: types.CallbackButton):
    user_id = callback.from_user.wa_id
    user_states.set(user_id, "vendedor_luis")
    print("Vendedor Luis asignado manualmente")
    print(f"Estados actuales de: {user_id} {user_states.get(user_id)}")
            
    
# TODO: posiblemente para preguntas random a la IA
# @wa.on_callback_button(filters.matches("query_ia"))
# async def query_ia(client: WhatsApp, callback: types.CallbackButton):
#     reply_msg = await callback.reply("↓ Ingresa la pregunta para la IA ↓")
#     response_user = await reply_msg.wait_for_reply(filters=filters.text)
#     text_response_user = response_user.text
    
#     response_ia_cart = await response_ia(text_response_user)
    
#     await callback.reply_text(f"{response_ia_cart}")

@wa.on_callback_button(filters.matches("register_cart_test"))
async def register_cart_test(client: WhatsApp, callback: types.CallbackButton):
    await callback.reply_text(f"Registrando carrito...")
    
    cart = Carts(
        id=0, 
        phone_number="91054321", 
        marca="Marca de prueba final",
        num_fab=123,
        nombre="Carrito de prueba",
        precio=1000.00,
        fech_reg=f"{datetime.now()}",
        fech_mod=f"{datetime.now()}",
        text_llegada="Llegada de prueba",
        vendedor="Vendedor de prueba"
    )
    
    await register_cart_handler(client, callback, cart)

@wa.on_callback_button(filters.matches("get_carts")) 
async def getCarritosAll(client: WhatsApp, callback: types.CallbackButton):
    await callback.reply_text(f"Hello {callback.from_user.name}, I am a WhatsApp bot built with PyWa!")
    await listar_carritos(client, callback)
    
@app.get("/")
async def root():
    return {"status": "running"}
    
@app.get("/status")
async def root():
    return {"status": "running"}