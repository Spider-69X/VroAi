from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import json

# ===== Database =====
DB_FILE = "vro_ai_qa.json"
try:
    with open(DB_FILE, "r") as f:
        qa_db = json.load(f)
except:
    qa_db = {}

def save_db():
    with open(DB_FILE, "w") as f:
        json.dump(qa_db, f)

# ===== Commands =====
def start(update: Update, context: CallbackContext):
    update.message.reply_text("🤖 Hi! I'm Vro AI.\nUse /help to see commands.")

def help_command(update: Update, context: CallbackContext):
    update.message.reply_text(
        "/train question | answer - Teach me something\n/list - Show trained Q&A"
    )

def train(update: Update, context: CallbackContext):
    try:
        text = update.message.text.split(" ", 1)[1]
        question, answer = text.split("|")
        qa_db[question.strip().lower()] = answer.strip()
        save_db()
        update.message.reply_text(f"✅ Learned: {question.strip()} -> {answer.strip()}")
    except:
        update.message.reply_text("⚠️ Use format: /train question | answer")

def list_qa(update: Update, context: CallbackContext):
    if not qa_db:
        update.message.reply_text("Vro AI hasn’t learned anything yet.")
        return
    msg = "\n".join([f"{q} -> {a}" for q, a in qa_db.items()])
    update.message.reply_text(msg)

def reply_message(update: Update, context: CallbackContext):
    msg = update.message.text.lower()
    answer = qa_db.get(msg, "🤔 I don't know that yet. Use /train to teach me!")
    update.message.reply_text(answer)

# ===== Main =====
def main():
    TOKEN = "7902788210:AAFuZikswt5r0XXNlHUpNRWDnhbOTNGtDE0"  # <- Put your BotFather token here
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("help", help_command))
    dp.add_handler(CommandHandler("train", train))
    dp.add_handler(CommandHandler("list", list_qa))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, reply_message))

    print("🤖 Vro AI is running...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
