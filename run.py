from handlers import get_labelers
from app import bot
from vkbottle import BaseStateGroup
import logging


class MenuState(BaseStateGroup):
    START = "start"
    INFO = "info"


logging.basicConfig(level=logging.INFO)
logging.getLogger("vkbottle").setLevel(logging.INFO)


for labeler in get_labelers(bot):
    print(labeler, "LABELER")
    bot.labeler.load(labeler)


if __name__ == "__main__":
    bot.run_forever()
