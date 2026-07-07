from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from database import get_user
import random

TOKEN = "8792328231:AAH-aAM2-70R6-7GxIw4z9YbXFnC1RmsH1A"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = get_user(
        update.effective_user.id,
        update.effective_user.username or update.effective_user.first_name
    )

    await update.message.reply_text(
        f"👋 سلام {update.effective_user.first_name}\n"
        f"📏 اندازه فعلی: {user[2]} سانتی‌متر\n\n"
        "دستورها:\n"
        "/grow\n"
        "/profile\n"
        "/top"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("GrowBot Online ✅")

app.run_polling()
