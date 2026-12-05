from vkbottle.bot import BotLabeler, Message, MessageEvent, rules
from vkbottle import (
    Keyboard,
    BaseStateGroup,
    Text,
    KeyboardButtonColor,
    Callback,
    GroupEventType,
    BaseStateGroup,
)

import asyncio

labeler = BotLabeler()
KEYBOARDS = {
    "test_kb": (Keyboard(inline=False).add(Callback("test", {"cmd": "callback2"})))
}


@labeler.private_message(text="Начать")
async def main_message(message: Message):
    await message.reply(
        "Привет! Я пока для теста и ничего не умею, но вот тебе кнопка",
        keyboard=KEYBOARDS["test_kb"].get_json(),
    )


@labeler.raw_event(
    GroupEventType.MESSAGE_EVENT,
    MessageEvent,
    rules.PayloadRule({"cmd": "callback2"}),
)
async def show_snackbar(event: MessageEvent):
    await event.open_link("https://example.com")


_bot = None


def register_main(bot):
    global _bot
    _bot = bot
    return labeler
