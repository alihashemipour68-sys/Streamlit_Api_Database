import telebot
# from telebot import apihelper
import base
import app_api

# --- تنظیمات پروکسی برای v2ray ---
# معمولاً v2ray روی این آدرس و پورت در ویندوز یا لینوکس کار می‌کند
# apihelper.proxy = {'https': 'socks5h://127.0.0.1:10808'} 
# اگر پروکسی شما HTTP است، خط بالا را کامنت کنید و خط زیر را فعال کنید:
# apihelper.proxy = {'https': 'http://127.0.0.1:10808'}

bot = telebot.TeleBot(base.TOKEN)

# ۱. دستور استارت (اصلاح کلمه commands)
@bot.message_handler(commands=['start'])
def say_hello(message):
    bot.send_message(message.chat.id, text='Welcome To APH Bot')

# ۲. دستور راهنمایی
@bot.message_handler(commands=['help', 'contact'])
def support(message):
    bot.reply_to(message, text="Please Call To Help Center With 1554")

# ۳. دستور اخبار (منوی شیشه‌ای با لینک)
@bot.message_handler(commands=['news'])
def show_news(message):
    markup = telebot.types.InlineKeyboardMarkup()
    btn1 = telebot.types.InlineKeyboardButton(text='Sport News', url='https://www.varzesh3.com/')
    btn2 = telebot.types.InlineKeyboardButton(text='Economic News', url='https://www.entekhab.ir/')
    
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, 'Choose One Of The Following Options:', reply_markup=markup)

# ۴. دستور منو (استفاده از کیبورد معمولی برای هماهنگی با شرط‌های متنی شما)
@bot.message_handler(commands=['menu'])
def show_menu(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = telebot.types.KeyboardButton(text='Call Us')
    btn2 = telebot.types.KeyboardButton(text='About Us')
    btn3 = telebot.types.KeyboardButton(text='Comeback')
    
    markup.add(btn1, btn2, btn3)
    bot.send_message(message.chat.id, 'Choose One Of The Following Options:', reply_markup=markup)
    
# ۵. بخش فیلم (اصلاح message.text.id به message.chat.id)
@bot.message_handler(commands=['movie'])
def show_msg(message):
    msg = bot.send_message(message.chat.id, '🎬 لطفا نام فیلم مورد نظر را تایپ کنید:')
    bot.register_next_step_handler(msg, show_movie_info)

def show_movie_info(message):
    movie_name = message.text
    
    # دریافت متن مرتب شده از فایل app_api
    result = app_api.get_movie_by_name(movie_name)
    
    # اضافه کردن parse_mode='Markdown' برای قشنگ‌تر شدن فونت‌ها در تلگرام
    bot.send_message(message.chat.id, result, parse_mode='Markdown')
# ۶. پاسخ به دکمه‌های متنی منو (اصلاح غلط‌های املایی chat.id)
@bot.message_handler(func=lambda message: True)
def answer_to_other_msg(message):
    if message.text == "Call Us":
        email = "support@gmail.com"
        mobile = "09168050292"
        info = f'📧 Email: {email} \n📱 Mobile: {mobile}'
        bot.send_message(message.chat.id, text=info)
        
    elif message.text == "About Us":
        bot.send_message(message.chat.id, text='We are an education team with 20 years of experience.')
        
    elif message.text == "Comeback":
        markup = telebot.types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, text="Menu closed.", reply_markup=markup)

if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()