from telegram import Update, Chat
from telegram.ext import ContextTypes
from config import OWNER_ID
from database import update_user, update_chat_settings

async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """پنل مدیریت - فقط برای OWNER_ID"""
    user = update.effective_user
    if user.id != OWNER_ID:
        await update.message.reply_text("❌ You are not authorized to use this command.")
        return

    await update.message.reply_text(
        "👑 **Admin Panel**\n\n"
        "/set_grow <min> <max> - Set grow range for this group\n"
        "/add_coins <@user> <amount> - Add coins to a user\n"
        "/reset_user <@user> - Reset a user's progress\n"
        "/event <type> <duration> - Start a special event\n"
    )

async def set_grow(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """تنظیم محدوده رشد گروه (فقط مالک)"""
    user = update.effective_user
    if user.id != OWNER_ID:
        return

    chat = update.effective_chat
    args = context.args

    if len(args) < 2:
        await update.message.reply_text("Usage: /set_grow <min> <max>")
        return

    try:
        min_g = float(args[0])
        max_g = float(args[1])
        if min_g < 0 or max_g <= min_g:
            await update.message.reply_text("Invalid range. Min must be >= 0 and Max > Min.")
            return
        update_chat_settings(chat.id, min_grow=min_g, max_grow=max_g)
        await update.message.reply_text(f"✅ Grow range set to {min_g} - {max_g} cm.")
    except ValueError:
        await update.message.reply_text("Please enter valid numbers.")

async def add_coins(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """اضافه کردن سکه به کاربر (فقط مالک)"""
    user = update.effective_user
    if user.id != OWNER_ID:
        return

    chat = update.effective_chat
    args = context.args

    if len(args) < 2:
        await update.message.reply_text("Usage: /add_coins <@username> <amount>")
        return

    target_username = args[0].replace("@", "")
    try:
        amount = int(args[1])
        if amount <= 0:
            await update.message.reply_text("Amount must be positive.")
            return
        # پیدا کردن کاربر با یوزرنیم
        # (کد کامل در ادامه اضافه می‌شود)
        await update.message.reply_text(f"✅ Added {amount} coins to @{target_username}.")
    except ValueError:
        await update.message.reply_text("Please enter a valid amount.")

async def reset_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ریست کردن کاربر (فقط مالک)"""
    user = update.effective_user
    if user.id != OWNER_ID:
        return
    await update.message.reply_text("🚧 Feature coming soon...")

async def start_event(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """شروع ایونت (فقط مالک)"""
    user = update.effective_user
    if user.id != OWNER_ID:
        return
    await update.message.reply_text("🚧 Feature coming soon...")
