from pywa_async import types
from model.User import User
from services.user_service import register_user_service

async def register_user_handler(client, msg: types.CallbackButton, user: User):
    await register_user_service(user, msg)