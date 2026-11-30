import telebot

TOKEN = "8847042022:AAEsicisffKacfB52cWltdY09jT4OogUogQ"
VIDEO_FILE_ID = "AAMCBAADGQEAAylrDegvILlV8_pdpBPISDFC3NHJ4wACxCIAAvsCcFDni4-K8Sj1KwEAB20AAz0E"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    try:
        bot.send_video(message.chat.id, VIDEO_FILE_ID, caption="🎬 ویدیوی درخواستی شما")
    except Exception as e:
        bot.reply_to(message, "خطا در ارسال ویدیو.")

print("Bot is starting...")
bot.infinity_polling()
