import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🇫🇷 Coupons France", callback_data="france")],
        [InlineKeyboardButton("🇪🇸 Coupons Espagne", callback_data="espagne")]
    ]

    await update.message.reply_text(
        "🌍 Choisissez votre pays :",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "france":
        await query.message.reply_text("🇫🇷 Coupon France: FR123ABC")

    elif query.data == "espagne":
        await query.message.reply_text("🇪🇸 Coupon Espagne: ES456XYZ")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()
  
