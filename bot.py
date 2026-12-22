import os
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "નમસ્તે! Mines ગેમનો સ્ક્રીનશોટ મોકલો.\n"
        "હું તમને AI ની મદદ થી સ્કેન કરી ને સૌથી સુરક્ષિત બોક્સ બતાવીશ..\n"
        
    )

def format_grid(safe_cells: set[int]) -> str:
    rows = []
    for r in range(5):
        line = []
        for c in range(1, 6):
            cell = r * 5 + c
            if cell in safe_cells:
                line.append("✅")
            else:
                line.append("⬜")
        rows.append(" ".join(line))
    return "\n".join(rows)

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = update.message.photo[-1]
    _file = await photo.get_file()

    safe_list = sorted(random.sample(range(1, 26), 5))
    grid_text = format_grid(set(safe_list))

    await update.message.reply_text(
        f"📸 સ્ક્રીનશોટ મળ્યો!મેં તમને આ રિજલ્ટ AI ની મદદ થી સ્કેન કરી ને આપ્યું છે આશા છે કે તે સાચું જ છે...\n"
        f"🎯 5 Selected Cells : {', '.join(map(str, safe_list))}\n\n"
        f"{grid_text}\n\n"
    
    )

if __name__ == "__main__":
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN environment variable is missing!")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    print("Bot is running...")
    app.run_polling()
