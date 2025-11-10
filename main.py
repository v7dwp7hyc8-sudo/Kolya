
import telebot

bot = telebot.TeleBot('8537732386:AAFZUeOXehYM14kZg3irTZNl1k2uKLHvqLk')

# 🔑 Твой Telegram ID (куда бот будет отправлять ответы)
OWNER_ID = 7113598805  # <-- сюда подставь свой ID

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Как тебя зовут?")
    bot.register_next_step_handler(message, get_name)

def get_name(message):
    name = message.text
    bot.send_message(message.chat.id, "Отлично! Чем ты занимаешься?")
    bot.register_next_step_handler(message, lambda msg: get_field(msg, name))

def get_field(message, name):
    field = message.text

    # 📩 Отправляем тебе (владельцу)
    bot.send_message(OWNER_ID, f"Новая заявка:\nИмя: {name}\nСфера: {field}")

    # 💬 Отправляем пользователю подтверждение
    bot.send_message(message.chat.id, "Спасибо! Мы свяжемся с тобой ✨")

bot.polling(non_stop=True)