import asyncio
import threading

from pyrogram import Client, filters
from pyrogram.types import Message, CallbackQuery

from config import API_ID, API_HASH, BOT_TOKEN, DB_CHANNEL
from keep_alive import run_keep_alive
from pinger import self_ping
from handlers import (
    start_handler, index_handler, filter_handler,
    language_callback, quality_callback, back_callback,
    back_home_callback, how_to_use_callback, about_bot_callback,
    languages_callback, qualities_callback,
)
from force_sub import is_subscribed

# ─────────────────────────────────────────────────────────────────────────────
# Client
# ─────────────────────────────────────────────────────────────────────────────

app = Client(
    "cinemacityhub",
    api_id    = API_ID,
    api_hash  = API_HASH,
    bot_token = BOT_TOKEN,
)

# ─────────────────────────────────────────────────────────────────────────────
# Commands
# ─────────────────────────────────────────────────────────────────────────────

@app.on_message(filters.command("start"))
async def cmd_start(client: Client, message: Message):
    await start_handler(client, message)


@app.on_message(filters.command("ping"))
async def cmd_ping(client: Client, message: Message):
    await message.reply("🏓 Pong! CinemaCityHub is alive and running.")


@app.on_message(filters.command("status"))
async def cmd_status(client: Client, message: Message):
    from config import RENDER_URL, BOT_VERSION
    await message.reply(
        "✅ **CinemaCityHub Status**\n\n"
        f"🤖 Version: **{BOT_VERSION}**\n"
        f"☁️ Server: Render Free Tier\n"
        f"🌐 URL: `{RENDER_URL or 'Not set'}`\n"
        "🔄 Self-ping: Every 10 min\n"
        "📦 DB: MongoDB Atlas"
    )


@app.on_message(filters.command("help"))
async def cmd_help(client: Client, message: Message):
    await message.reply(
        "╔══════════════════════╗\n"
        "║   🎬 CINEMACITYHUB    ║\n"
        "╚══════════════════════╝\n\n"
        "**Commands:**\n\n"
        "/start — Welcome screen\n"
        "/ping  — Check bot status\n"
        "/status — Server info\n"
        "/help  — This message\n\n"
        "**How to search:**\n"
        "Just type any movie name in the group!\n\n"
        "— **CinemaCityHub**"
    )


# ─────────────────────────────────────────────────────────────────────────────
# Auto-index files posted to DB channel
# ─────────────────────────────────────────────────────────────────────────────

@app.on_message(filters.channel & filters.chat(DB_CHANNEL))
async def auto_index(client: Client, message: Message):
    await index_handler(client, message)


# ─────────────────────────────────────────────────────────────────────────────
# Movie search — any text in group triggers search
# ─────────────────────────────────────────────────────────────────────────────

@app.on_message(
    filters.group
    & filters.text
    & ~filters.command(["start", "help", "ping", "status"])
)
async def search_movie(client: Client, message: Message):
    await filter_handler(client, message)


# ─────────────────────────────────────────────────────────────────────────────
# Callback query handlers
# ─────────────────────────────────────────────────────────────────────────────

@app.on_callback_query(filters.regex(r"^lang\|"))
async def on_language(client: Client, cq: CallbackQuery):
    await language_callback(client, cq)


@app.on_callback_query(filters.regex(r"^quality\|"))
async def on_quality(client: Client, cq: CallbackQuery):
    await quality_callback(client, cq)


@app.on_callback_query(filters.regex(r"^back\|"))
async def on_back(client: Client, cq: CallbackQuery):
    await back_callback(client, cq)


@app.on_callback_query(filters.regex("^back_home$"))
async def on_back_home(client: Client, cq: CallbackQuery):
    await back_home_callback(client, cq)


@app.on_callback_query(filters.regex("^how_to_use$"))
async def on_how_to_use(client: Client, cq: CallbackQuery):
    await how_to_use_callback(client, cq)


@app.on_callback_query(filters.regex("^about_bot$"))
async def on_about(client: Client, cq: CallbackQuery):
    await about_bot_callback(client, cq)


@app.on_callback_query(filters.regex("^languages$"))
async def on_languages(client: Client, cq: CallbackQuery):
    await languages_callback(client, cq)


@app.on_callback_query(filters.regex("^qualities$"))
async def on_qualities(client: Client, cq: CallbackQuery):
    await qualities_callback(client, cq)


@app.on_callback_query(filters.regex("^check_sub$"))
async def on_check_sub(client: Client, cq: CallbackQuery):
    if await is_subscribed(client, cq.from_user.id):
        await cq.message.delete()
        await cq.answer(
            "✅ Verified! Now search for a movie.", show_alert=True)
    else:
        await cq.answer(
            "❌ You haven't joined yet! Please join first.", show_alert=True)


# ─────────────────────────────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────────────────────────────

async def main():
    # Start keep-alive HTTP server in background thread
    thread = threading.Thread(target=run_keep_alive, daemon=True)
    thread.start()

    # Start self-ping task
    asyncio.create_task(self_ping())

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("  🎬  CinemaCityHub Bot Starting...")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    await app.start()
    me = await app.get_me()
    print(f"  ✅  Logged in as @{me.username}")
    print(f"  🌐  Keep-alive: port 8080")
    print(f"  🔄  Self-ping: every 10 min")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    # Run forever
    await asyncio.Event().wait()


if __name__ == "__main__":
    asyncio.run(main())
