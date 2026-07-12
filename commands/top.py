from telegram import Update, Chat
from telegram.ext import ContextTypes
from database import get_top_users

async def top(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat

    if chat.type == Chat.PRIVATE:
        await update.message.reply_text("❌ این دستور فقط در گروه‌ها کار می‌کنه.")
        return

    users = get_top_users(chat.id, limit=10)

    if not users:
        await update.message.reply_text("هنوز کسی توی این گروه رشد نکرده!")
        return

    text = "🏆 **۱۰ نفر برتر این گروه**\n\n"
    for i, u in enumerate(users, 1):
        medal = {1: "🥇", 2: "🥈", 3: "🥉"}.get(i, f"{i}.")
        name = f"@{u['username']}" if u['username'] else u['first_name'] or "ناشناس"
        text += f"{medal} {name} → **{u['size']}** سانتی‌متر\n"

    await update.message.reply_text(text)
