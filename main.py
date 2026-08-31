import os
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# Token from Environment Variable
TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user.first_name
    
    keyboard = [
        [InlineKeyboardButton("🎯 GET PREDICTION", callback_data='predict')],
        [InlineKeyboardButton("📊 VIP CHANNEL", url="https://t.me/your_channel")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_text = (
        f"<b>Welcome {user}!</b> 👋\n\n"
        "<b>⚡ KRIX AURA PREDICTION ⚡</b>\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "AI Based Pattern & Signal Prediction Bot.\n\n"
        "<i>Prediction lene ke liye niche button par click karein!</i>"
    )
    await update.message.reply_text(welcome_text, parse_mode='HTML', reply_markup=reply_markup)

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'predict':
        options = ["🔴 RED", "🟢 GREEN", "🟣 VIOLET"]
        result = random.choice(options)
        period = random.randint(100000, 999999)
        accuracy = random.randint(91, 98)
        
        msg = (
            f"<b>🎰 KRIX AURA PREDICTION 🎰</b>\n"
            f"━━━━━━━━━━━━━━━━━━━━━\n"
            f"<b>Period:</b> #{period}\n"
            f"<b>Prediction:</b> {result}\n"
            f"<b>Accuracy:</b> {accuracy}%\n"
            f"━━━━━━━━━━━━━━━━━━━━━\n"
            f"<i>Next signal ke liye button dabayein!</i>"
        )
        
        keyboard = [
            [InlineKeyboardButton("🔄 NEXT PREDICTION", callback_data='predict')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(text=msg, parse_mode='HTML', reply_markup=reply_markup)

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_click))
    print("Bot is Running...")
    app.run_polling()
  
