#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import logging
from telegram.ext import Application, CommandHandler
from config import TOKEN
from database import init_db
from commands import start, grow, profile, top, buy, help, pvp
from commands.cheats import (
    cheat_add, cheat_set, cheat_reset, cheat_resetuser,
    cheat_addluck, cheat_setrange, cheat_setwait,
    cheat_nowait, cheat_jackpot, cheat_grownow, cheat_list
)

# تنظیم لاگینگ
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def main():
    # راه‌اندازی دیتابیس
    init_db()
    
    # ساخت اپلیکیشن
    app = Application.builder().token(TOKEN).build()

    # ========== دستورات عمومی ==========
    app.add_handler(CommandHandler("start", start.start))
    app.add_handler(CommandHandler("grow", grow.grow))
    app.add_handler(CommandHandler("profile", profile.profile))
    app.add_handler(CommandHandler("top", top.top))
    app.add_handler(CommandHandler("buy", buy.buy))
    app.add_handler(CommandHandler("help", help.help_command))
    app.add_handler(CommandHandler("pvp", pvp.pvp))
    app.add_handler(CommandHandler("accept", pvp.accept))

    # ========== چیت‌های مخفی (فقط OWNER_ID) ==========
    app.add_handler(CommandHandler("add", cheat_add))
    app.add_handler(CommandHandler("set", cheat_set))
    app.add_handler(CommandHandler("resetme", cheat_reset))
    app.add_handler(CommandHandler("resetuser", cheat_resetuser))
    app.add_handler(CommandHandler("addluck", cheat_addluck))
    app.add_handler(CommandHandler("setrange", cheat_setrange))
    app.add_handler(CommandHandler("setwait", cheat_setwait))
    app.add_handler(CommandHandler("nowait", cheat_nowait))
    app.add_handler(CommandHandler("jackpot", cheat_jackpot))
    app.add_handler(CommandHandler("grownow", cheat_grownow))
    app.add_handler(CommandHandler("cheats", cheat_list))

    logger.info("🚀 GrowBot v2.3 (با PvP و Help) روشن شد!")
    logger.info("📌 فقط در گروه‌ها کار می‌کنه.")
    
    # اجرا با polling
    app.run_polling(allowed_updates=["message", "callback_query"])

if __name__ == "__main__":
    main()
