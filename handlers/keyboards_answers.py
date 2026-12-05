from vkbottle.bot import BotLabeler, Message
from vkbottle import Keyboard, Text
import asyncio

from vkbottle import GroupEventType, BaseStateGroup
from vkbottle.bot import MessageEvent
import json

labeler = BotLabeler()

from vkbottle import (
    Callback,
    GroupEventType,
    GroupTypes,
    Keyboard,
    ShowSnackbarEvent,
    KeyboardButtonColor,
)
from vkbottle.bot import Bot, Message, rules, MessageEvent

state_kb = (
    Keyboard(inline=False)
    .add(Text("тестик намбер ван", {"testik": "тестик намбер ван"}))
    .row()
    .add(Text("тестик намбер ту", {"testik": "тестик намбер ту"}))
    .get_json()
)


class MenuState(BaseStateGroup):
    START = "start"
    INFO = "info"


@labeler.private_message(state=None, text="тест states")
async def test_states(message: Message):
    await message.reply("Выбери тестик", keyboard=state_kb)
    await _bot.state_dispenser.set(message.peer_id, MenuState.INFO)


@labeler.private_message(state=MenuState.INFO, payload_map=[("testik", str)])
async def info_item_handler(message: Message):
    payload: dict = message.get_payload_json()
    await message.answer(f"Круто! мне тоже нравится как работает {message.text}")


async def show_snackbar(event: MessageEvent):
    await event.show_snackbar("Сейчас я исчезну")
    await event.send_message("тестик")


# internal holder for bot, set in register()
@labeler.raw_event(
    GroupEventType.MESSAGE_EVENT,
    MessageEvent,
    rules.PayloadRule({"cmd": "callback2"}),
)
async def show_snackbar(event: MessageEvent):
    await event.open_link("example.com")


_bot = None


def register_keyboards(bot):
    global _bot
    _bot = bot
    return labeler
