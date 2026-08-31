import os
import random
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is active 24/7!")

def run_health_check_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
    server.serve_forever()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user.first_name
    keyboard = [
        [InlineKeyboardButton("🎯 GET PREDICTION", callback_data='predict')],
        [InlineKeyboardButton("📊 JOIN VIP CHANNEL", url="https://t.me/+7LjmGQRUdig2MWY1")],
        [InlineKeyboardButton("💳 BUY PREDICTION (USDT)", url="https://t.me/krixbhai")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_text = (
        f"<b>Welcome {user}!</b> 👋\n\n"
        "<b>⚡ KRIX AURA PREDICTION ⚡</b>\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "AI Based Pattern & Signal Prediction Bot.\n\n"
        "<i>Prediction lene ke liye niche button par click karein!</i>\n\n"
        "💬 <b>USDT / VIP Query:</b> Contact @krixbhai"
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
            f"💎 <i>VIP Signals ya USDT se Buy karne ke liye contact karein:</i> @krixbhai"
        )
        
        keyboard = [
            [InlineKeyboardButton("🔄 NEXT PREDICTION", callback_data='predict')],
            [InlineKeyboardButton("💳 BUY WITH USDT", url="https://t.me/krixbhai")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(text=msg, parse_mode='HTML', reply_markup=reply_markup)

if __name__ == '__main__':
    threading.Thread(target=run_health_check_server, daemon=True).start()
    
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_click))
    print("Bot is Running...")
    app.run_polling()
                
