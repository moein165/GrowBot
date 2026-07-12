from telegram import Update
from telegram.ext import ContextTypes
from config import OWNER_ID
from database import get_user, update_user, get_db, get_chat_settings, update_chat_settings
import random
import datetime

# فقط OWNER_ID اجازه داره
def is_owner(user_id):
    return user_id == OWNER_ID

async def cheat_add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    chat = update.effective_chat
    args = context.args
    if len(args) < 1:
        await update.message.reply_text("📝 /add عدد")
        return
    try:
        amount = float(args[0])
    except:
        await update.message.reply_text("❌ عدد معتبر نیست")
        return
    data = get_user(user.id, chat.id, user.username, user.first_name)
    new_size = round(data['size'] + amount, 2)
    update_user(user.id, chat.id, size=new_size)
    await update.message.reply_text(f"✅ سایز جدید: {new_size}")

async def cheat_set(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    chat = update.effective_chat
    args = context.args
    if len(args) < 2:
        await update.message.reply_text("📝 /set @user عدد")
        return
    target = args[0].replace("@", "")
    try:
        amount = float(args[1])
    except:
        await update.message.reply_text("❌ عدد معتبر نیست")
        return
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM users WHERE username = ? AND chat_id = ?", (target, chat.id))
    row = cursor.fetchone()
    if not row:
        await update.message.reply_text(f"❌ کاربر @{target} پیدا نشد")
        conn.close()
        return
    cursor.execute("UPDATE users SET size = ? WHERE user_id = ? AND chat_id = ?", (amount, row[0], chat.id))
    conn.commit()
    conn.close()
    await update.message.reply_text(f"✅ سایز @{target} = {amount}")

async def cheat_reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    chat = update.effective_chat
    update_user(user.id, chat.id, size=0, total_grows=0, luck=0)
    await update.message.reply_text("🧹 ریست شد")

async def cheat_resetuser(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    chat = update.effective_chat
    args = context.args
    if len(args) < 1:
        await update.message.reply_text("📝 /resetuser @user")
        return
    target = args[0].replace("@", "")
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM users WHERE username = ? AND chat_id = ?", (target, chat.id))
    row = cursor.fetchone()
    if not row:
        await update.message.reply_text(f"❌ کاربر @{target} پیدا نشد")
        conn.close()
        return
    cursor.execute("UPDATE users SET size = 0, total_grows = 0, luck = 0 WHERE user_id = ? AND chat_id = ?", (row[0], chat.id))
    conn.commit()
    conn.close()
    await update.message.reply_text(f"✅ @{target} ریست شد")

async def cheat_addluck(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    chat = update.effective_chat
    args = context.args
    if len(args) < 1:
        await update.message.reply_text("📝 /addluck عدد")
        return
    try:
        amount = int(args[0])
    except:
        await update.message.reply_text("❌ عدد معتبر نیست")
        return
    target_user = None
    if len(args) >= 2:
        target_user = args[1].replace("@", "")
    if target_user:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT user_id, luck FROM users WHERE username = ? AND chat_id = ?", (target_user, chat.id))
        row = cursor.fetchone()
        if not row:
            await update.message.reply_text(f"❌ @{target_user} پیدا نشد")
            conn.close()
            return
        new_luck = row[1] + amount
        cursor.execute("UPDATE users SET luck = ? WHERE user_id = ? AND chat_id = ?", (new_luck, row[0], chat.id))
        conn.commit()
        conn.close()
        await update.message.reply_text(f"✅ {amount} شانس به @{target_user} اضافه شد")
    else:
        data = get_user(user.id, chat.id, user.username, user.first_name)
        new_luck = data['luck'] + amount
        update_user(user.id, chat.id, luck=new_luck)
        await update.message.reply_text(f"✅ {amount} شانس به خودت اضافه شد")

async def cheat_setrange(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    chat = update.effective_chat
    args = context.args
    if len(args) < 2:
        await update.message.reply_text("📝 /setrange min max")
        return
    try:
        min_g = float(args[0])
        max_g = float(args[1])
    except:
        await update.message.reply_text("❌ عدد معتبر نیست")
        return
    update_chat_settings(chat.id, min_grow=min_g, max_grow=max_g)
    await update.message.reply_text(f"✅ محدوده رشد: {min_g} تا {max_g}")

async def cheat_setwait(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    chat = update.effective_chat
    args = context.args
    if len(args) < 2:
        await update.message.reply_text("📝 /setwait min max")
        return
    try:
        min_w = int(args[0])
        max_w = int(args[1])
    except:
        await update.message.reply_text("❌ عدد معتبر نیست")
        return
    update_chat_settings(chat.id, wait_min_hours=min_w, wait_max_hours=max_w)
    await update.message.reply_text(f"✅ زمان انتظار: {min_w} تا {max_w} ساعت")

async def cheat_nowait(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    chat = update.effective_chat
    past = (datetime.datetime.now() - datetime.timedelta(days=1)).isoformat()
    update_user(user.id, chat.id, wait_until=past)
    await update.message.reply_text("✅ زمان انتظار غیرفعال شد")

async def cheat_jackpot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    chat = update.effective_chat
    args = context.args
    if len(args) >= 1:
        target = args[0].replace("@", "")
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT user_id, size FROM users WHERE username = ? AND chat_id = ?", (target, chat.id))
        row = cursor.fetchone()
        if not row:
            await update.message.reply_text(f"❌ @{target} پیدا نشد")
            conn.close()
            return
        new_size = round(row[1] + 100, 2)
        cursor.execute("UPDATE users SET size = ? WHERE user_id = ? AND chat_id = ?", (new_size, row[0], chat.id))
        conn.commit()
        conn.close()
        await update.message.reply_text(f"🎉 +۱۰۰ سانتی به @{target}")
    else:
        data = get_user(user.id, chat.id, user.username, user.first_name)
        new_size = round(data['size'] + 100, 2)
        update_user(user.id, chat.id, size=new_size)
        await update.message.reply_text(f"🎉 +۱۰۰ سانتی به خودت")

async def cheat_grownow(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    chat = update.effective_chat
    data = get_user(user.id, chat.id, user.username, user.first_name)
    grow = round(random.uniform(4, 25), 2)
    new_size = round(data['size'] + grow, 2)
    new_total = data['total_grows'] + 1
    update_user(user.id, chat.id, size=new_size, total_grows=new_total)
    await update.message.reply_text(f"🌱 +{grow} سانتی (سایز: {new_size})")

async def cheat_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if not is_owner(user.id):
        return
    await update.message.reply_text(
        "📜 **چیت‌ها:**\n"
        "/add عدد\n/set @user عدد\n/resetme\n/resetuser @user\n"
        "/addluck عدد [@user]\n/setrange min max\n/setwait min max\n"
        "/nowait\n/jackpot [@user]\n/grownow"
    )
