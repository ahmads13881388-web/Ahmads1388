import telebot
import os
from flask import Flask
from threading import Thread

TOKEN = "8847042022:AAEsicisffKacfB52cWltdY09jT4OogUogQ"
VIDEO_FILE_ID = "AAMCBAADGQEAAylrDegvILlV8_pdpBPISDFC3NHJ4wACxCIAAvsCcFDni4-K8Sj1KwEAB20AAz0E"

bot = telebot.TeleBot(TOKEN)
app = Flask(_name_)

@app.route('/')
def home():
    return "Bot is running successfully!"

def run():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))

def keep_alive():
    t = Thread(target=run)
    t.start()

@bot.message_handler(commands=['start'])
def send_welcome(message):
    try:
        bot.send_video(message.chat.id, VIDEO_FILE_ID, caption="🎬 ویدیوی درخواستی شما")
    except Exception as e:
        bot.reply_to(message, "خطا در ارسال ویدیو.")

if name == "main":
    keep_alive()
    bot.infinity_polling()
