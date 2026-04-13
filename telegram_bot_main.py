import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from openai import OpenAI

TELEGRAM_BOT_TOKEN = "8756289712:AAEHiGu54wqkpmsUeyymwA1GcLsP1FCUBuE"
OPENAI_API_KEY = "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"

client = OpenAI(api_key=OPENAI_API_KEY)
logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я AI бот. Напиши мне что-нибудь!")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("/start - Начать\n/help - Помощь")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": user_message}]
    )
    reply = response.choices[0].message.content
    await update.message.reply_text(reply)

app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.run_polling()
