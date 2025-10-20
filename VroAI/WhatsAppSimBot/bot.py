from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
import time
import random

# Replace with your bot token
TOKEN = "8217343109:AAFT7VbdmzKZb283NPGVmtLtK3o_H4vRJiU"

def start(update, context):
    update.message.reply_text(
        "👋 Welcome to Vro  WhatsApp Bot!\nUse /unban to simulate unban."
    )


def unban(update, context):
    user = update.message.from_user.first_name
    msg = update.message.reply_text("🔄 Processing unban request...")
    
    # progress
    for i in range(0, 101, 20):
        time.sleep(1)
        msg.edit_text(f"🔄 Processing unban request... {i}%")
    
    # Random success/fail 
    if random.choice([True, False]):
        msg.edit_text(f"✅ Congratulations {user}! Your WhatsApp account is  been processed please check on it in the next 48 hours 🎉")
    else:
        msg.edit_text(f"❌ Sorry {user}, unban failed. Try again later.")

def unknown(update, context):
    update.message.reply_text("❓ Unknown command. Use /ban or /unban.")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("ban", ban))
    dp.add_handler(CommandHandler("unban", unban))
    dp.add_handler(MessageHandler(Filters.command, unknown))

    print("🤖 Bot is running...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
