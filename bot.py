import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("8254192049:AAE_43oRh111BXzbIWSZYCg69PnW1DPDhak")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Hello! I’m Vro AI — developed by Lumora Tech. How can I assist you today?")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text
    # Placeholder response — later replaced by your trained AI
    response = f"Vro AI: {user_input[::-1]}"  # Reverses text just for demo
    await update.message.reply_text(response)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

if __name__ == "__main__":
    print("🤖 Vro AI is active and listening...")
    app.run_polling()
