from vkbottle import Bot, API
import os, time

TOKEN = str(os.getenv("TOKEN"))
print(TOKEN[:5], "TEST")

bot = Bot(token=TOKEN)
api = API(token=TOKEN)
