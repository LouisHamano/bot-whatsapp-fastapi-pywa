from pywa_async import types
from model.Carts import Carts
from services.carrito_service import obtener_carritos
from services.carrito_service import register_cart_service
from services.carrito_service import update_cart_service

async def register_cart_handler(client, msg: types.CallbackButton, cart: Carts):
    await register_cart_service(cart, msg)
    
async def update_cart_handler(client, msg: types.CallbackButton, cart: Carts):
    await update_cart_service(cart, msg)

async def listar_carritos(client, msg: types.CallbackButton):

    carritos = obtener_carritos()

    if not carritos:
        await msg.reply_text("No hay carritos registrados.")
        return

    respuesta = "🚗 Carritos disponibles:\n\n"

    for carrito in carritos:
        fecha_reg = carrito['fech_reg']
        fecha_mod = carrito['fech_mod']
        
        if hasattr(fecha_reg, 'strftime'):
            fecha_reg = fecha_reg.strftime('%d/%m/%Y %H:%M:%S')
            
        elif isinstance(fecha_reg, str):
            fecha_reg = fecha_reg.split('.')[0]

        if hasattr(fecha_mod, 'strftime'):
            fecha_mod = fecha_mod.strftime('%d/%m/%Y %H:%M:%S')
            
        elif isinstance(fecha_mod, str):
            fecha_mod = fecha_mod.split('.')[0]

        respuesta += (
            f"Marca: {carrito['marca']}\n"
            f"N° Fabricación: {carrito['num_fab']}\n"
            f"Nombre: {carrito['nombre']}\n"
            f"Precio: S/{carrito['precio']}\n"
            f"Llegada: {carrito['text_llegada']}\n"
            f"Fecha de registro: {fecha_reg}\n"
            f"Fecha de modificación: {fecha_mod}\n\n"
        )

    await msg.reply_text(respuesta)