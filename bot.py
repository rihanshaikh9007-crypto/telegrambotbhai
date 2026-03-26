from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils import executor
import logging
import random

API_TOKEN = "8694277322:AAHhDc9nS3v9EzSxrxr0POYbxOszmDW0rYQ"
ADMIN_ID = 1484173564

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

logging.basicConfig(level=logging.INFO)

channels = []  # store channel links

IMAGE_URL = "https://files.catbox.moe/wcfmqd.jpg"


# 🔑 KEY
def generate_key():
    return random.randint(1000000000, 9999999999)


# 🚀 START
@dp.message_handler(commands=['start'])
async def start(msg: types.Message):

    kb = InlineKeyboardMarkup(row_width=1)

    for ch in channels:
        kb.add(InlineKeyboardButton("🔥 Join Channel", url=ch))

    kb.add(InlineKeyboardButton("✅ VERIFY", callback_data="verify"))

    text = """
👻 Sab channels join karo phir VERIFY dabao

𝗛𝗲𝗹𝗹𝗼 𝗨𝘀𝗲𝗿 👻 𝐁𝐎𝐓

ALL CHANNEL JOIN 🥰

𝐇𝐎𝐖 𝐓𝐎 𝐆𝐄𝐍𝐄𝐑𝐀𝐓𝐄 𝐊𝐄𝐘 💀
👉 CLICK HERE
https://t.me/setupchanel_0/60
"""

    await bot.send_photo(msg.chat.id, IMAGE_URL, caption=text, reply_markup=kb)


# 🔘 VERIFY BUTTON
@dp.callback_query_handler(lambda c: c.data == "verify")
async def verify(call: types.CallbackQuery):
    await call.message.answer("❗ Channel me request bhejo fir key milega")


# 🔥 JOIN REQUEST DETECT
@dp.chat_join_request_handler()
async def join_request(event: types.ChatJoinRequest):
    user_id = event.from_user.id

    key = generate_key()

    try:
        await bot.send_message(user_id, f"""
👻 Hello User

✅ Request detected

🔑 Key - {key}

📥 DRIP SCINET APK:
https://www.mediafire.com/file/if3uvvwjbj87lo2/DRIPCLIENT_v6.2_GLOBAL_AP.apks/file
""")
    except:
        pass


# 👑 ADMIN PANEL
@dp.message_handler(commands=['admin'])
async def admin(msg: types.Message):
    if msg.from_user.id != ADMIN_ID:
        return

    kb = InlineKeyboardMarkup()
    kb.add(
        InlineKeyboardButton("➕ Add Channel", callback_data="add"),
        InlineKeyboardButton("❌ Remove Channel", callback_data="remove"),
        InlineKeyboardButton("📋 List Channels", callback_data="list")
    )

    await msg.answer("⚙️ Admin Panel", reply_markup=kb)


# ➕ ADD
@dp.callback_query_handler(lambda c: c.data == "add")
async def add(call: types.CallbackQuery):
    if call.from_user.id != ADMIN_ID:
        return

    await call.message.answer("Send channel join link")
    dp.current_state(user=call.from_user.id).set_state("add")


# ➖ REMOVE
@dp.callback_query_handler(lambda c: c.data == "remove")
async def remove(call: types.CallbackQuery):
    if call.from_user.id != ADMIN_ID:
        return

    await call.message.answer("Send link to remove")
    dp.current_state(user=call.from_user.id).set_state("remove")


# 📋 LIST
@dp.callback_query_handler(lambda c: c.data == "list")
async def list_ch(call: types.CallbackQuery):
    if not channels:
        await call.message.answer("No channels")
        return

    await call.message.answer("\n".join(channels))


# 💬 HANDLE ADMIN INPUT
@dp.message_handler()
async def handle(msg: types.Message):
    if msg.from_user.id != ADMIN_ID:
        return

    state = dp.current_state(user=msg.from_user.id)

    if state.state == "add":
        channels.append(msg.text)
        await msg.answer("✅ Channel Added")
        await state.finish()

    elif state.state == "remove":
        if msg.text in channels:
            channels.remove(msg.text)
            await msg.answer("❌ Removed")
        else:
            await msg.answer("Not found")
        await state.finish()


# 🚀 RUN
if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
