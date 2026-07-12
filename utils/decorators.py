from functools import wraps
from telegram import Update
from telegram.ext import ContextTypes
from config import OWNER_ID

def group_only(func):
    """دکوریتور: فقط اجازه‌ی اجرا در گروه‌ها را می‌دهد"""
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        chat = update.effective_chat
        if chat.type in ["private", "bot"]:
            await update.message.reply_text("❌ This command only works in groups.")
            return
        return await func(update, context, *args, **kwargs)
    return wrapper

def owner_only(func):
    """دکوریتور: فقط مالک ربات می‌تواند اجرا کند"""
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        user = update.effective_user
        if user.id != OWNER_ID:
            await update.message.reply_text("❌ You are not authorized to use this command.")
            return
        return await func(update, context, *args, **kwargs)
    return wrapper

def error_handler(func):
    """دکوریتور: مدیریت خطاهای دستورات"""
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        try:
            return await func(update, context, *args, **kwargs)
        except Exception as e:
            await update.message.reply_text(f"❌ An error occurred: {str(e)}")
            raise e
    return wrapper
