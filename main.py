from peewee import *
from model.Character import Character
from bot import Vk_bot
import asyncio

vk_bot = Vk_bot()

asyncio.run(Vk_bot.run(vk_bot))
