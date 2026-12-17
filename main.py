import telebot
from telebot import types
import random

TELEGRAM_BOT_TOKEN = "9268779164:AAFnTWmRMotTzcuMHEPS3fSJtjPUCLbnu8Y"
bot=telebot.TeleBot(TELEGRAM_BOT_TOKEN)
@bot.message_handler(commands=['start'])
def start_message(message):
  bot.send_message(message.chat.id,"Привет ✌️ ")

@bot.message_handler(content_types='text')
def message_reply(message):
    list = ["анекдот 1", "анекдот 2", "анекдот 3", "анекдот 4", "анекдот 5"]
    if message.text=="анекдот":
        bot.send_message(message.chat.id, list[random.randint(0,len(list)-1)])



bot.infinity_polling()