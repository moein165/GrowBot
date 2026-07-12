from telegram import Update, Chat
from telegram.ext import ContextTypes
from database import get_user

async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    user = update.effective_user

    if chat.type == Chat.PRIVATE:
        await update.message.reply_text("❌ این دستور فقط در گروه‌ها کار می‌کنه.")
        return

    data = get_user(user.id, chat.id, user.username, user.first_name)
    luck = data.get('luck', 0)

    # محاسبه شانس‌ها
    pvp_chance = 50 + luck  # پایه ۵۰٪ + هر شانس ۱٪
    jackpot_chance = 2 + (luck * 2)  # پایه ۲٪ + هر شانس ۲٪

    await update.message.reply_text(
        f"👤 **پروفایل {user.first_name}**\n\n"
        f"📏 سایز: **{data['size']}** سانتی‌متر\n"
        f"🌱 تعداد رشد: **{data['total_grows']}**\n"
        f"🍀 شانس‌های خریداری‌شده: **{luck}**\n\n"
        f"⚔️ شانس برد در PvP: **{pvp_chance}%**\n"
        f"🎰 شانس جکپات (+۱۰۰ سانتی): **{jackpot_chance}%**\n\n"
        f"💡 با دستور /buy می‌تونی با ۳۵۰ سانتی‌متر یه شانس بخری."
    )
