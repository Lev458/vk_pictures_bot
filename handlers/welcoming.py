from vkbottle.bot import BotLabeler, Message
from vkbottle import Keyboard, BaseStateGroup, Text, KeyboardButtonColor, Callback
import asyncio

labeler = BotLabeler()


"""hello_kb = Keyboard(inline=True)
    .add(Text('наша'))
        KeyboardButton(label="Перейти в группу", url="https://vk.com/your_group_name"),
        KeyboardButton(label="Перейти в чат", url="https://vk.com/club234242332")"""


None_kb = Keyboard(one_time=True, inline=False).get_json()

hello_kb = (
    Keyboard(one_time=False)
    .add(Callback("Callback-кнопка 1", payload={"cmd": "callback"}))
    .add(
        Callback("Callback-кнопка 2 открытие ссылки", payload={"cmd": "callback2"}),
        color=KeyboardButtonColor.PRIMARY,
    )
    .row()
    .add(Text("тест цвета"), color=KeyboardButtonColor.POSITIVE)
    .add(Text("тест states"))
    .row()
    .add(Callback("Назад", payload={"cmd": "back"}))
    .get_json()
)


@labeler.private_message(text="Начать")
async def hello_handler(message: Message):
    send_message = await message.answer(
        "НИЧЕГО НЕ ДЕЛАЙТЕ В БОТЕ!!! Пока он создан для тестирования", keyboard=hello_kb
    )


@labeler.message(text="тест11")
async def cmd_testsuper(message: Message):
    await message.answer("тест блока welcome", keyboard=None_kb)
    await asyncio.sleep(10)
    await message.answer("тест2")


@labeler.message()
async def hi_handler_2(message: Message):
    # Защита от пустого текста и типов, не являющихся строкой
    text = (message.text or "").strip().lower()
    if text not in {"привет", "всем привет"}:
        return  # не мешаем дальнейшей обработке другими labeler'ами

    # Получаем пользователя через message.bot (без глобальных переменных)
    try:
        user_id = message.from_id
        user_info = await _bot.api.users.get(user_ids=user_id)
        first_name = user_info[0].first_name
        last_name = user_info[0].last_name
        await message.answer(f"Привет, {first_name} {last_name}")
    except Exception as e:
        # Логируем и не поднимаем исключение, чтобы не прерывать остальные обработчики
        print("hi_handler_2 error:", e)


_bot = None


def register_welcome(bot):
    global _bot
    _bot = bot
    return labeler

