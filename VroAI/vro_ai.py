import json
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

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

# ===== Command Functions =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Hi! I'm Vro AI.\nUse /help to see commands.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/train question | answer - Teach me something\n/list - Show trained Q&A"
    )

async def train(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        text = update.message.text.split(" ", 1)[1]
        question, answer = text.split("|")
        qa_db[question.strip().lower()] = answer.strip()
        save_db()
        await update.message.reply_text(f"✅ Learned: {question.strip()} -> {answer.strip()}")
    except:
        await update.message.reply_text("⚠️ Use format: /train question | answer")

async def list_qa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not qa_db:
        await update.message.reply_text("Vro AI hasn’t learned anything yet.")
        return
    msg = "\n".join([f"{q} -> {a}" for q, a in qa_db.items()])
    await update.message.reply_text(msg)

async def reply_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text.lower()
    answer = qa_db.get(msg, "🤔 I don't know that yet. Use /train to teach me!")
    await update.message.reply_text(answer)

# ===== Main =====
def main():
    TOKEN = "7902788210:AAFuZikswt5r0XXNlHUpNRWDnhbOTNGtDE0"  # <-- Replace with your BotFather token
    app = ApplicationBuilder().token(TOKEN).build()

    # Add command handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("train", train))
    app.add_handler(CommandHandler("list", list_qa))

    # Add message handler
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_message))

    print("🤖 Vro AI is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
