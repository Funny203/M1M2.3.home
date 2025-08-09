import telebot
from config import TOKEN
import os



bot = telebot.TeleBot(TOKEN)

@bot.message_handler(message=['start'])
def send_welcome(message):
    bot.reply_to(message.chat.id, 'Привет я бот')


@bot.message_handler(content_types=['photo'])
def photo_handler(message):
    get_file = bot.get_file(message.photo.file_id)
    fname = os.path.basename(get_file.file_path)
    downloaded_file = bot.download_file(get_file.file_path)
    try: 
       with open(fname, 'wb') as f: 
            f.write(downloaded_file)
       bot.reply_to(message.chat.id, 'Фото успешно сохраненно!')
    except Exception as e:
        bot.reply_to(message.chat.id, "Что-то пошло не так...")
    #finally:
        #os.remove(fname)



class Car:
    def __init__(self):
        self.brand = None
        self.color = None
    
    def set_info(self, brand, color):
        self.brand = brand
        self.color = color
        return f"Модель автомобиля: {self.brand}, цвет: {self.color}"
 
                   
car_inf = Car()

@bot.message_handler(message=['car'])
def car(message):
    color_brand = telebot.util.extract_arguments(message.text).split()
    brand = color_brand[0]
    color = color_brand[1]
    car_inf.set_info(brand, color)
    bot.reply_to(message, car_inf.set_info())

bot.infinity_polling()