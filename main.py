import os
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🛡 GuardBot запущен! Я готов защищать группу.")

@bot.message_handler(commands=['help'])
def help(message):
    bot.reply_to(message, "Команды:\n/start — запуск\n/help — помощь\n/id — узнать ID чата")

@bot.message_handler(commands=['id'])
def chat_id(message):
    bot.reply_to(message, f"ID этого чата: {message.chat.id}")

@bot.message_handler(func=lambda message: True)
def moderation(message):
    if message.chat.type in ['group', 'supergroup']:
        if message.text and ('http://' in message.text or 'https://' in message.text or 't.me/' in message.text):
            try:
                bot.delete_message(message.chat.id, message.message_id)
                bot.reply_to(message, "🚫 Ссылки запрещены!")
            except Exception:
                pass

print("GuardBot запущен!")
bot.infinity_polling()
