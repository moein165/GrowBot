import random
from telegram import Update, Chat
from telegram.ext import ContextTypes
from database import get_user, update_user, get_db

# دیکشنری برای نگهداری چالش‌های فعال (همیشگی)
active_challenges = {}

async def pvp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    user = update.effective_user

    if chat.type == Chat.PRIVATE:
        await update.message.reply_text("❌ این دستور فقط در گروه‌ها کار می‌کنه.")
        return

    args = context.args
    if len(args) < 1:
        await update.message.reply_text(
            "📝 **راهنمای چالش**\n\n"
            "فرمت: /pvp مقدار\n"
            "مثال: /pvp 100\n\n"
            "💰 مقدار شرط به سانتی‌متر است.\n"
            "هرکس بخواد با /accept بپذیره."
        )
        return

    try:
        bet = float(args[0])
        if bet <= 0:
            await update.message.reply_text("❌ مقدار شرط باید مثبت باشد!")
            return
    except:
        await update.message.reply_text("❌ مقدار شرط معتبر نیست!")
        return

    # بررسی موجودی کاربر
    user_data = get_user(user.id, chat.id, user.username, user.first_name)
    if user_data['size'] < bet:
        await update.message.reply_text(
            f"❌ سایزت **{user_data['size']}** سانتی‌متره.\n"
            f"💰 نمیتونی {bet} سانتی‌متر شرط ببندی!"
        )
        return

    # حذف چالش قبلی این کاربر (اگه داشته باشه)
    for cid in list(active_challenges.keys()):
        if active_challenges[cid]['challenger_id'] == user.id and active_challenges[cid]['chat_id'] == chat.id:
            del active_challenges[cid]

    # ذخیره چالش جدید
    challenge_id = f"{chat.id}_{user.id}"
    active_challenges[challenge_id] = {
        'chat_id': chat.id,
        'challenger_id': user.id,
        'challenger_name': user.first_name,
        'bet': bet
    }

    await update.message.reply_text(
        f"⚔️ **چالش جدید!**\n\n"
        f"👤 {user.first_name} با **{bet}** سانتی‌متر چالش ایجاد کرد!\n"
        f"📝 هرکس می‌خواد با /accept بپذیره.\n\n"
        f"♾️ این چالش تا زمانی که کسی نپذیره، فعال می‌مونه."
    )


async def accept(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    user = update.effective_user

    if chat.type == Chat.PRIVATE:
        await update.message.reply_text("❌ این دستور فقط در گروه‌ها کار می‌کنه.")
        return

    # پیدا کردن چالش فعال در این گروه
    active_challenge = None
    challenge_id = None

    for cid, challenge in active_challenges.items():
        if challenge['chat_id'] == chat.id:
            active_challenge = challenge
            challenge_id = cid
            break

    if not active_challenge:
        await update.message.reply_text("❌ هیچ چالش فعالی در این گروه وجود نداره.\nبا /pvp مقدار یک چالش جدید بساز.")
        return

    # چک کردن اینکه خودش چالش رو نساخته باشه
    if user.id == active_challenge['challenger_id']:
        await update.message.reply_text("❌ نمی‌تونی چالش خودت رو بپذیری!")
        return

    # دریافت اطلاعات مبارزه
    challenger_id = active_challenge['challenger_id']
    bet = active_challenge['bet']
    challenger_name = active_challenge['challenger_name']

    # حذف چالش از لیست (چون قراره انجام بشه)
    del active_challenges[challenge_id]

    # دریافت اطلاعات کاربران
    challenger_data = get_user(challenger_id, chat.id)
    opponent_data = get_user(user.id, chat.id, user.username, user.first_name)

    # چک کردن موجودی حریف
    if opponent_data['size'] < bet:
        await update.message.reply_text(
            f"❌ سایزت **{opponent_data['size']}** سانتی‌متره.\n"
            f"💰 نمیتونی {bet} سانتی‌متر شرط ببندی!\n\n"
            f"💡 چالش {challenger_name} با {bet} سانتی‌متر هنوز پابرجاست."
        )
        # چالش رو دوباره برگردون
        active_challenges[challenge_id] = {
            'chat_id': chat.id,
            'challenger_id': challenger_id,
            'challenger_name': challenger_name,
            'bet': bet
        }
        return

    # ========== محاسبه شانس ==========
    challenger_luck = challenger_data.get('luck', 0)
    opponent_luck = opponent_data.get('luck', 0)
    
    challenger_pvp_chance = 50 + challenger_luck
    opponent_pvp_chance = 50 + opponent_luck
    
    challenger_roll = random.randint(1, 100)
    opponent_roll = random.randint(1, 100)
    
    challenger_won = challenger_roll <= challenger_pvp_chance
    opponent_won = opponent_roll <= opponent_pvp_chance

    # ========== نتیجه مبارزه ==========
    if challenger_won and not opponent_won:
        # برنده: چلنجر
        new_challenger_size = round(challenger_data['size'] + bet, 2)
        new_opponent_size = round(opponent_data['size'] - bet, 2)
        
        update_user(challenger_id, chat.id, size=new_challenger_size)
        update_user(user.id, chat.id, size=new_opponent_size)
        
        await update.message.reply_text(
            f"⚔️ **نتیجه مبارزه!**\n\n"
            f"🥇 **{challenger_name}** برنده شد!\n"
            f"📈 +{bet} سانتی‌متر به سایزش اضافه شد.\n"
            f"📏 سایز جدید: **{new_challenger_size}** سانتی‌متر\n\n"
            f"📉 {user.first_name} {bet} سانتی‌متر از دست داد.\n"
            f"📏 سایز جدید: **{new_opponent_size}** سانتی‌متر"
        )
        
    elif opponent_won and not challenger_won:
        # برنده: حریف
        new_challenger_size = round(challenger_data['size'] - bet, 2)
        new_opponent_size = round(opponent_data['size'] + bet, 2)
        
        update_user(challenger_id, chat.id, size=new_challenger_size)
        update_user(user.id, chat.id, size=new_opponent_size)
        
        await update.message.reply_text(
            f"⚔️ **نتیجه مبارزه!**\n\n"
            f"🥇 **{user.first_name}** برنده شد!\n"
            f"📈 +{bet} سانتی‌متر به سایزش اضافه شد.\n"
            f"📏 سایز جدید: **{new_opponent_size}** سانتی‌متر\n\n"
            f"📉 {challenger_name} {bet} سانتی‌متر از دست داد.\n"
            f"📏 سایز جدید: **{new_challenger_size}** سانتی‌متر"
        )
        
    else:
        # مساوی
        await update.message.reply_text(
            f"⚔️ **مبارزه مساوی شد!**\n\n"
            f"🤝 هیچکس سایزی از دست نداد.\n"
            f"📏 سایز {challenger_name}: **{challenger_data['size']}**\n"
            f"📏 سایز {user.first_name}: **{opponent_data['size']}**\n\n"
            f"💡 دفعه بعد دوباره امتحان کن!"
        )
