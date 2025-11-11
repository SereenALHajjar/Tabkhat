from telegram import KeyboardButton, ReplyKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
from dotenv import load_dotenv
import os
import random

from database import Dish, session

load_dotenv()


user_states = {}

keyboard = [
    [KeyboardButton("اقترح لي طبخة")],
    [KeyboardButton("ابحث بالمكونات")]
]
reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 أهلاً بك في بوت الطبخ السوري!\n"
        "اختر من القائمة بالأسفل 👇",
        reply_markup=reply_markup
    )


def find_dishes_by_ingredients(user_ingredients):
    user_ingredients = set([i.strip() for i in user_ingredients])
    matching_dishes = []

    for dish in session.query(Dish).all():
        dish_ingredients = set([ing.name for ing in dish.ingredients])
        common = user_ingredients & dish_ingredients
        if common:
            matching_dishes.append((dish, len(common)))

    matching_dishes.sort(key=lambda x: x[1], reverse=True)
    return [dish.name for dish, _ in matching_dishes[:5]]


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip()

    if user_states.get(user_id) == "waiting_for_ingredients":
        ingredients = [i.strip() for i in text.split(",")]
        dishes = find_dishes_by_ingredients(ingredients)

        if dishes:
            result = "🍽️ بناءً على المكونات التي أرسلتها، يمكنك تحضير:\n\n"
            result += "\n".join(f"- {d}" for d in dishes)
        else:
            result = "😅 لم أجد أي طبخة تناسب هذه المكونات."

        await update.message.reply_text(result, reply_markup=reply_markup)
        user_states.pop(user_id, None)
        return

    if text == "اقترح لي طبخة":
        dish = random.choice(session.query(Dish).all()).name
        await update.message.reply_text(f"إليك اقتراحي لليوم: 🍲 {dish}", reply_markup=reply_markup)
        return

    if text == "ابحث بالمكونات":
        user_states[user_id] = "waiting_for_ingredients"
        await update.message.reply_text(
            "أرسل لي المكونات التي لديك مفصولة بفواصل مثل:\n\n"
            "🍅 طماطم, دجاج, أرز",
            reply_markup=reply_markup
        )
        return

    await update.message.reply_text(
        "اختر من الأزرار بالأسفل 👇",
        reply_markup=reply_markup
    )


def main():
    token = os.getenv("TELEGRAM_TOKEN")
    if not token:
        print("⚠️ TELEGRAM_TOKEN not found in .env file.")
        return

    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    print("🤖 Bot started... ready for users!")
    app.run_polling()


if __name__ == "__main__":
    main()
