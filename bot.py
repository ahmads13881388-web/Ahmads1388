import telebot
from telebot import types

TOKEN = "8809717229:AAH-TCkOl1pnRn1iJ1Iu3VMBhG4K0CIFj8I"
CHANNEL_USERNAME = "@Ahmads1388pp"
VIDEO_FILE_ID = "AAMCBAADGQEAA4BrEF_L1CTZdRrtZgZNxhI8cjzdBwAC8SMAAro_gVCrV7uDFnHY-AEAB20AAz0E"

bot = telebot.TeleBot(TOKEN)

def check_subscription(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        if member.status in ['member', 'administrator', 'creator']:
            return True
        return False
    except Exception as e:
        return False

@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    
    if check_subscription(user_id):
        try:
            bot.send_video(message.chat.id, VIDEO_FILE_ID, caption="🎬 ویدیوی درخواستی شما\nاز اینکه کانال ما را دنبال می‌کنید سپاسگزاریم!")
        except Exception as e:
            bot.reply_to(message, "خطا در ارسال ویدیو.")
    else:
        markup = types.InlineKeyboardMarkup()
        join_button = types.InlineKeyboardButton("📢 عضویت در کانال", url=f"https://t.me/{CHANNEL_USERNAME[1:]}")
        markup.add(join_button)
        
        bot.send_message(
            message.chat.id, 
            "برای دریافت ویدیو، ابتدا باید در کانال ما عضو شوید. بعد از عضویت، دوباره /start را بزنید.", 
            reply_markup=markup
        )

print("Bot is starting...")
bot.infinity_polling()
