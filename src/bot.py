from telegram import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler, MessageHandler, filters
from dotenv import load_dotenv
import os
import random

load_dotenv()


dishes = [
    "كبسة دجاج",
    "مسخن",
    "فتوش",
    "شيش طاووق",
    "محشي ورق عنب"
]

keyboard = [
    [KeyboardButton("اقترح لي طبخة")]
]

reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 أهلاً بك في بوت الطبخ السوري!", reply_markup=reply_markup)

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if text == "اقترح لي طبخة":
        dish = random.choice(dishes)
        await update.message.reply_text(f"إليك اقتراحي لليوم: {dish}", reply_markup=reply_markup)

def main():
    token = os.getenv("TELEGRAM_TOKEN")
    if not token:
        print("TELEGRAM_TOKEN not found in .env")
        return

    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    print("Bot started... ready for users")
    app.run_polling()

if __name__ == "__main__":
    main()