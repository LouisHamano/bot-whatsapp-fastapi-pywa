from pywa_async import types
from services.carrito_service import obtener_carritos

async def listar_carritos(client, msg: types.CallbackButton):

    carritos = obtener_carritos()
    # print("Carritos obtenidos: ", carritos)

    if not carritos:
        await msg.reply_text("No hay carritos registrados.")
        return

    respuesta = "🚗 Carritos disponibles:\n\n"

    for NOMBRE, PRECIO, STOCK, FECH_REG in carritos:

        respuesta += (
            f"Marca: {NOMBRE}\n"
            f"Precio: S/{PRECIO}\n"
            f"Stock: {STOCK} unidades\n"
            f"Fecha de registro: {FECH_REG}\n\n"
        )

    await msg.reply_text(respuesta)