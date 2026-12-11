
import os
import asyncio
from dotenv import load_dotenv
from aiohttp import web
from pyrogram import Client, filters, idle
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

load_dotenv()

API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

app = Client(
    "TANIYA_MUSIC",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)


@app.on_message(filters.command("start"))
async def start(client, message):
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🎵 Play Music", callback_data="play"),
            InlineKeyboardButton("📃 Queue", callback_data="queue")
        ],
        [
            InlineKeyboardButton("📚 Playlist", callback_data="playlist"),
            InlineKeyboardButton("⚙️ Settings", callback_data="settings")
        ],
        [
            InlineKeyboardButton("❔ Help", callback_data="help")
        ]
    ])

    await message.reply_text(
        "🎧 **ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ ᴛᴀɴɪʏᴀ ᴍᴜsɪᴄ**\n\n"
        "Your music companion on Telegram.\n\n"
        "✦ Search your favourite songs\n"
        "✦ Manage your playlists\n"
        "✦ Enjoy music controls\n\n"
        "Choose an option below:",
        reply_markup=keyboard
    )


@app.on_callback_query()
async def callbacks(client, query):
    messages = {
        "play": "🎵 Send a song name to search.",
        "queue": "📃 Your music queue is currently empty.",
        "playlist": "📚 Playlist feature is coming soon.",
        "settings": "⚙️ Settings will be available soon.",
        "help": "❔ Commands: /start, /play, /help"
    }

    await query.answer()
    await query.message.reply_text(
        messages.get(query.data, "Unknown option.")
    )


@app.on_message(filters.command("help"))
async def help_command(client, message):
    await message.reply_text(
        "**ᴛᴀɴɪʏᴀ ᴍᴜsɪᴄ — Help**\n\n"
        "/start - Start bot\n"
        "/help - Help menu\n"
        "/play - Music search (coming soon)"
    )


async def health(request):
    return web.Response(text="TANIYA MUSIC is running!")


async def main():
    print("TANIYA MUSIC is starting...")

    await app.start()

    server = web.Application()
    server.router.add_get("/", health)
    server.router.add_get("/health", health)

    runner = web.AppRunner(server)
    await runner.setup()

    port = int(os.environ.get("PORT", 10000))
    site = web.TCPSite(runner, "0.0.0.0", port)

    await site.start()

    print(f"TANIYA MUSIC ONLINE on port {port}")

    await idle()

    await runner.cleanup()
    await app.stop()


if __name__ == "__main__":
    asyncio.run(main())
