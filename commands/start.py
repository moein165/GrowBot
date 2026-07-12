from telegram import Update, Chat
from telegram.ext import ContextTypes
from database import get_user

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    user = update.effective_user

    if chat.type == Chat.PRIVATE:
        await update.message.reply_text(
            "❌ این ربات فقط در گروه‌ها کار می‌کنه.\n"
            "لطفاً من رو به گروه خود اضافه کن."
        )
        return

    get_user(user.id, chat.id, user.username, user.first_name)

    await update.message.reply_text(
        f"🍆 به GrowBot خوش اومدی، {user.first_name}!\n\n"
        "هر روز با /grow رشد کن.\n"
        "با /buy می‌تونی با ۳۵۰ سانتی‌متر یه شانس بخری.\n"
        "شانس‌ها شانس جکپات (+۱۰۰ سانتی) و شانس برد در PvP رو افزایش می‌دن.\n"
        "با /profile اطلاعات خودت رو ببین.\n"
        "با /top برترین‌های گروه رو ببین.\n\n"
        "موفق باشی! 💪"
    )
