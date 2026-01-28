import telebot
import os

TOKEN = os.environ.get("8539109397:AAHRoD1NVAvj9jlx9egRB1ShPbUyAb80dU8")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id, "Я бот, запущенный с айфона 📱")

bot.polling()
