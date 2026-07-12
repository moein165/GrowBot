from telegram import Update, Chat
from telegram.ext import ContextTypes

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat

    if chat.type == Chat.PRIVATE:
        await update.message.reply_text("❌ این دستور فقط در گروه‌ها کار می‌کنه.")
        return

    msg = (
        "📖 **راهنمای ربات GrowBot**\n\n"
        "🌱 **/grow** - رشد کن (بین ۴ تا ۲۵ سانتی‌متر)\n"
        "   هر بار رشد، بین ۸ تا ۲۲ ساعت منتظر بمون.\n\n"
        "👤 **/profile** - پروفایل خودت رو ببین\n"
        "   سایز، تعداد رشد، شانس‌ها و درصدها.\n\n"
        "🏆 **/top** - برترین‌های گروه\n"
        "   ۱۰ نفر برتر رو نشون میده.\n\n"
        "🛒 **/buy** - خرید شانس با ۳۵۰ سانتی‌متر\n"
        "   هر شانس = +۲٪ شانس جکپات و +۱٪ شانس PvP.\n\n"
        "⚔️ **/pvp مقدار** - ایجاد چالش با یه مقدار شرط\n"
        "   مثال: /pvp 100\n"
        "   هرکس می‌خواد با /accept بپذیره.\n\n"
        "✅ **/accept** - پذیرش چالش فعال در گروه\n"
        "   برنده مبارزه مشخص میشه و سایزها به‌روز می‌شن.\n\n"
        "❓ **/help** - همین راهنما\n\n"
        "💡 نکته: شانس جکپات = ۲٪ + (تعداد شانس‌ها × ۲)\n"
        "💡 شانس PvP = ۵۰٪ + (تعداد شانس‌ها × ۱)\n"
        "♾️ چالش‌ها تا زمانی که کسی نپذیره، فعال می‌مونن.\n\n"
        "موفق باشی! 💪"
    )

    await update.message.reply_text(msg)

