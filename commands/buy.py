from telegram import Update, Chat
from telegram.ext import ContextTypes
from database import get_user, update_user

async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    user = update.effective_user

    if chat.type == Chat.PRIVATE:
        await update.message.reply_text("❌ این دستور فقط در گروه‌ها کار می‌کنه.")
        return

    user_data = get_user(user.id, chat.id, user.username, user.first_name)
    size = user_data['size']
    luck = user_data.get('luck', 0)

    COST = 350  # هزینه هر شانس به سانتی‌متر

    if size < COST:
        await update.message.reply_text(
            f"❌ سایزت **{size}** سانتی‌متره. برای خرید شانس به **{COST}** سانتی‌متر نیاز داری.\n"
            f"📏 **{COST - size}** سانتی‌متر دیگه رشد کن و دوباره امتحان کن."
        )
        return

    # کم کردن سایز و اضافه کردن شانس
    new_size = round(size - COST, 2)
    new_luck = luck + 1

    update_user(user.id, chat.id, size=new_size, luck=new_luck)

    await update.message.reply_text(
        f"✅ شانس خریداری شد!\n"
        f"📉 {COST} سانتی‌متر از سایزت کم شد.\n"
        f"📏 سایز جدید: **{new_size}** سانتی‌متر\n"
        f"🍀 شانس‌های تو: **{new_luck}**\n\n"
        f"✨ هر شانس = +۲٪ شانس جکپات (جایزه ۱۰۰ سانتی)\n"
        f"⚔️ هر شانس = +۱٪ شانس برد در PvP"
    )
