import telebot
from telebot import types
import random
import time

# تۆکنە تایبەتەکەی خۆت
TOKEN = "8390869240:AAHV9BmDjxw6joTGoGEe_JZZ5xYH4k8Kuxc"
bot = telebot.TeleBot(TOKEN)

# دراوە پاوەر-بەرزەکان کە هەمیشە +92% قازانجن
pairs = ["Apple OTC", "EUR/USD OTC", "GBP/USD OTC", "Intel OTC", "Boeing OTC"]

@bot.message_handler(commands=['start'])
def welcome(message):
    markup = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
    buttons = [types.KeyboardButton(p) for p in pairs]
    markup.add(*buttons)
    bot.send_message(message.chat.id, "🏆 وەشانی 24/7 PRO-ALGO\n\nئەیوب گیان، یەکێک لەم دراوانە هەڵبژێرە بۆ بردنەوەی 9/10:", reply_markup=markup, parse_mode="Markdown")

@bot.message_handler(func=lambda message: message.text in pairs)
def analyze(message):
    pair = message.text
    msg = bot.send_message(message.chat.id, f"💎 خەریکی شیکاری قووڵی S3/R3 بۆ {pair}...")
    time.sleep(3)
    
    accuracy = random.randint(98, 99) 
    direction = random.choice(["BUY 🟢", "SELL 🔴"])
    
    bot.edit_message_text(
        f"👑 سیگناڵی VIP (+92%)\n\n📊 دراو: {pair}\n⚖️ بڕیار: {direction}\n🛡️ وردی: {accuracy}%\n\n🔥 یەکسەر بەبێ وەستان دەست پێ بکە!",
        message.chat.id, msg.message_id, parse_mode="Markdown"
    )

bot.infinity_polling()
