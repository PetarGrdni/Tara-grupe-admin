import os
import asyncio
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.error import TelegramError

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHANNELS = ["@peromining", "@AirdropHunterPetarGrdni"]

MESSAGE_TEXT = "Daily CHECKINS ✨"

ALL_BUTTONS = [
    [
        InlineKeyboardButton("Cattea AI Game 🐱", url="https://t.me/CatteaAIbot/gameapp?startapp=rp_4034780"),
        InlineKeyboardButton("Duck My Duck 🦆", url="https://t.me/duckmyduck_bot?start=r2679782edec5dfac")
    ],
    [
        InlineKeyboardButton("Trumps Empire 🏰", url="https://t.me/TrumpsEmpireBot?start=friend=5960803223=adjust=1h9jgqbc"),
        InlineKeyboardButton("Tap X Battle 🟠", url="https://t.me/tapxbattle_bot/play?startapp=5ad6983c-05c1-48cd-a5a7-c52119053b74")
    ],
    [
        InlineKeyboardButton("Head Coin 🪙", url="https://t.me/head_coin_bot/start?startapp=bonusId5960803223"),
        InlineKeyboardButton("Catizen 🐈", url="https://t.me/catizenbot/gamecenter?startapp=p_44051337")
    ],
    [
        InlineKeyboardButton("Mem Hustle 🧠", url="https://t.me/MemHustle_bot/memHustle?startapp=eyJyZWZlcnJhbENvZGUiOiJiZWFkM2Q0N2NhIn0="),
        InlineKeyboardButton("PUParty 🎉", url="https://t.me/puparty_bot/index?startapp=10417837")
    ],
    [
        InlineKeyboardButton("Peromining 🟢", url="https://t.me/peromining"),
        InlineKeyboardButton("Airdrop Hunter PetarGrdni 🟢", url="https://t.me/AirdropHunterPetarGrdni")
    ],
    [
        InlineKeyboardButton("TikTok Gizmo Home Pro 🎵", url="https://www.tiktok.com/@gizmohomepro?_r=1&_t=ZN-91apZaUUMfW"),
        InlineKeyboardButton("X / Twitter Peroberic 🐦", url="https://x.com/peroberic?s=21")
    ]
]

async def post():
    bot = Bot(token=BOT_TOKEN)
    keyboard = InlineKeyboardMarkup(ALL_BUTTONS)
    
    for channel in CHANNELS:
        try:
            await bot.send_message(
                chat_id=channel,
                text=MESSAGE_TEXT,
                reply_markup=keyboard
            )
            print(f"✓ Posted to {channel}")
        except TelegramError as e:
            print(f"✗ Failed {channel}: {e}")
        await asyncio.sleep(1)

asyncio.run(post())
