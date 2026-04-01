# from fastapi import FastAPI
# from pywa import WhatsApp, types   # 👈 versión async
# from pywa.types import Message, Button

from config import *
from handlers.carrito import listar_carritos
from handlers.user import register_user_handler
from pywa_async import WhatsApp, filters, types
from fastapi import FastAPI
from model.User import User
from datetime import datetime

app = FastAPI()

wa = WhatsApp(
    phone_id=PHONE_NUMBER_ID,
    token=ACCESS_TOKEN,
    server=app,
    verify_token=VERIFY_TOKEN,
    app_secret=APP_SECRET
)

@wa.on_message(filters.matches("Hola", "Hi")) 
async def hello(client: WhatsApp, msg: types.Message):
    await msg.react("👋")
    await msg.reply_text(
        text=f"Hola {msg.from_user.name}!"
        + "\n Soy tu chatbot 🤖"
        + "\n ↓ Ingresa una opción ↓",
        buttons=[ # Add buttons to the reply
            types.Button(title="Registrarme", callback_data="register_user"),
            types.Button(title="Registrar Carrito", callback_data="insert_carts"),
            types.Button(title="Mis carritos", callback_data="get_carts")
        ]
    )
    # Use the `wait_for_reply` listener to wait for a reply from the user
    # reply_msg = await msg.reply("What's your age?")
    # response = await reply_msg.wait_for_reply(filters=filters.text)
    # age = response.text
    # await msg.reply_text(f"Your age is {age}.")

@wa.on_callback_button(filters.matches("register_user"))
async def register_user(client: WhatsApp, callback: types.CallbackButton):
    await callback.reply_text(f"Registrándote...")
    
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

@wa.on_callback_button(filters.matches("get_carts")) 
async def getCarritosAll(client: WhatsApp, callback: types.CallbackButton):
    await callback.reply_text(f"Hello {callback.from_user.name}, I am a WhatsApp bot built with PyWa!")
    await listar_carritos(client, callback)

# @wa.on_message()
# async def handle_message(msg: Message):
#     if msg.text == "/menu":
#         buttons = [
#             Button(title="Ver Carritos", id="carritos"),
#             Button(title="Ayuda", id="ayuda"),
#             Button(title="Salir", id="salir")
#         ]
#         await wa.send_message(
#             to=msg.from_user.wa_id,
#             text="📋 Menú principal:",
#             buttons=buttons
#         )


# @wa.on_message()
# async def handle_message(client: WhatsApp, msg: Message):
#     text = (msg.text or "").lower()

#     if "hola" in text:
#         await msg.reply_text("Hola 👋 Soy tu bot en WhatsApp (async).")

#     elif text == "/carritos":
#         await msg.reply_text("Comando usado → /carritos")
#         await listar_carritos(client, msg)
        
#     elif text == "/menu":
#         await client.send_buttons(
#             to=msg.from_user.wa_id,
#             text="📋 Menú principal\nSelecciona una opción:",
#             buttons=[
#                 {"id": "ver_carritos", "title": "🚗 Ver carritos"},
#                 {"id": "ver_deuda", "title": "💰 Ver deuda"},
#                 {"id": "agregar_carrito", "title": "➕ Agregar carrito"},
#             ]
#         )
#     else:
#         await msg.reply_text("No entendí tu mensaje 😅")

# @wa.on_message()
# async def handle_message(client: WhatsApp, msg: Message):
#     print("Go")
#     # print("TIPO:", msg.type)
#     # print("RAW:", msg)

#     # =========================
#     # SI ES BOTÓN
#     # =========================
#     if msg.type == "button":
#         print(f"tipo de button: {msg.type}")

#         button_id = (
#             getattr(msg.button, "callback_data", None)
#             or getattr(msg.button, "payload", None)
#         )

#         print("Button ID:", button_id)

#         if button_id == "ver_carritos":
#             await msg.reply_text("🚗 Mostrando carritos...")

#         elif button_id == "ver_deuda":
#             await msg.reply_text("💰 Mostrando deuda...")

#         elif button_id == "agregar_carrito":
#             await msg.reply_text("➕ Vamos a agregar un carrito.")

#         return

#     # =========================
#     # MENSAJE NORMAL
#     # =========================
#     text = (msg.text or "").lower()

#     if text == "/menu":
#         await client.send_message(
#             to=msg.from_user.wa_id,
#             text="📋 Menú principal",
#             buttons=[
#                 Button(title="🚗 Carritos", callback_data="ver_carritos"),
#                 Button(title="💰 Deuda", callback_data="ver_deuda"),
#                 Button(title="➕ Agregar", callback_data="agregar_carrito"),
#                 {"id": "ver_carritos", "title": "🚗 Carritos"}
#             ]
#         )
#     elif text == "/carritos":
#         await msg.reply_text("Comando usado → /carritos")
#         await listar_carritos(client, msg)
    
@app.get("/")
async def root():
    return {"status": "running"}
    
@app.get("/status")
async def root():
    return {"status": "running"}