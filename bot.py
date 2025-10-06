import os
import telebot
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
RECIPIENT = os.getenv('RECIPIENT')

if not BOT_TOKEN:
    raise ValueError("❌ BOT_TOKEN not found. Please check .env file.")

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "👋 Hello! This bot is working successfully!")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"You said: {message.text}")

if RECIPIENT:
    try:
        bot.send_message(RECIPIENT, "🤖 Bot started and is online!")
    except Exception as e:
        print("⚠️ Could not send startup message:", e)

print("✅ Bot is running...")
bot.infinity_polling()
