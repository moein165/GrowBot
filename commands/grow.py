import random
import datetime
from telegram import Update, Chat
from telegram.ext import ContextTypes
from database import get_user, update_user, get_chat_settings

async def grow(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    user = update.effective_user

    if chat.type == Chat.PRIVATE:
        await update.message.reply_text("❌ این دستور فقط در گروه‌ها کار می‌کنه.")
        return

    user_data = get_user(user.id, chat.id, user.username, user.first_name)
    settings = get_chat_settings(chat.id)

    now = datetime.datetime.now()
    wait_until = None
    if user_data.get('wait_until'):
        try:
            wait_until = datetime.datetime.fromisoformat(user_data['wait_until'])
        except:
            wait_until = None

    if wait_until and now < wait_until:
        remaining = (wait_until - now).total_seconds()
        hours = int(remaining // 3600)
        minutes = int((remaining % 3600) // 60)
        seconds = int(remaining % 60)
        await update.message.reply_text(
            f"⏳ صبر کن **{hours} ساعت {minutes} دقیقه {seconds} ثانیه** دیگه می‌تونی رشد کنی!"
        )
        return

    # رشد معمولی
    min_grow = settings.get('min_grow', 4.0)
    max_grow = settings.get('max_grow', 25.0)
    grow_amount = round(random.uniform(min_grow, max_grow), 2)

    # ========== شانس جایزه ۱۰۰ سانتی ==========
    luck = user_data.get('luck', 0)
    base_jackpot_chance = 2  # درصد پایه ۲٪
    extra_chance = luck * 2  # هر شانس +۲٪
    total_jackpot_chance = base_jackpot_chance + extra_chance

    jackpot_triggered = False
    if random.randint(1, 100) <= total_jackpot_chance:
        jackpot_triggered = True
        grow_amount += 100  # جایزه ۱۰۰ سانتی اضافه می‌شه

    # زمان انتظار بعدی
    wait_hours = random.randint(
        settings.get('wait_min_hours', 8),
        settings.get('wait_max_hours', 22)
    )
    wait_minutes = random.randint(0, 59)
    wait_seconds = random.randint(0, 59)
    wait_delta = datetime.timedelta(hours=wait_hours, minutes=wait_minutes, seconds=wait_seconds)
    next_wait_time = now + wait_delta

    new_size = round(user_data['size'] + grow_amount, 2)
    new_total = user_data['total_grows'] + 1

    update_user(
        user.id, chat.id,
        size=new_size,
        total_grows=new_total,
        last_grow_time=now.isoformat(),
        wait_until=next_wait_time.isoformat()
    )

    # ========== پیام موفقیت ==========
    msg = f"🌱 **{user.first_name}** رشد کرد **+{grow_amount}** سانتی‌متر!\n"
    msg += f"📏 سایز جدید: **{new_size}** سانتی‌متر\n"
    msg += f"🌱 تعداد رشد: **{new_total}**\n"
    msg += f"🍀 شانس‌های خریداری‌شده: **{luck}**\n"
    if jackpot_triggered:
        msg += "🎉 **جکپات! +۱۰۰ سانتی‌متر جایزه گرفتی!** 🎉\n"
    msg += f"\n⏳ رشد بعدی: **{wait_hours} ساعت {wait_minutes} دقیقه {wait_seconds} ثانیه** دیگه"

    await update.message.reply_text(msg)
