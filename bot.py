import telebot
from config import TOKEN
#from extensions import APIException, CryptoConverter
from telebot import types
import requests
import json

bot = telebot.TeleBot(TOKEN)
class APIException(Exception):
    pass

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Что ты умеешь?")
    btn2 = types.KeyboardButton("Начать работу")
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id,
        text="Привет, {0.first_name}! Я - новый бот, который должен удивить проверяющего SkillFactory".format(message.from_user), reply_markup=markup)


@bot.message_handler(content_types=['text'])
def func(message):
    global base, quote, total_quote, amount
    if (message.text == "Что ты умеешь?"):
        bot.send_message(message.chat.id, text='Я умею конвертировать одну валюту в другую, готов начинать?')
    elif (message.text == "Начать работу"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton("Доллар")
        btn2 = types.KeyboardButton("Рубль")
        btn3 = types.KeyboardButton("Евро")
        back = types.KeyboardButton("Вернуться в главное меню")
        markup.add(btn1, btn2, btn3, back)
        bot.send_message(message.chat.id, text="Имя Валюты, цену которой вы хотите узнать?", reply_markup=markup)

    elif (message.text == "Доллар"):
        base = "USD"
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton("рубль")
        btn2 = types.KeyboardButton("евро")
        markup.add(btn1, btn2)
        bot.send_message(message.chat.id, text="Имя Валюты, в которой надо узнать цену первой валюты?", reply_markup=markup)

    elif (message.text == "Рубль"):
        base = "RUB"
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton("доллар")
        btn2 = types.KeyboardButton("евро")
        markup.add(btn1, btn2)
        bot.send_message(message.chat.id, text="Имя Валюты, в которой надо узнать цену первой валюты?", reply_markup=markup)

    elif (message.text == "Евро"):
        base = "EUR"
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton("доллар")
        btn2 = types.KeyboardButton("рубль")
        markup.add(btn1, btn2)
        bot.send_message(message.chat.id, text="Имя Валюты, в которой надо узнать цену первой валюты?",
                         reply_markup=markup)


    elif (message.text == "рубль"):
        quote = "RUB"
        bot.send_message(message.chat.id, text="Введите количество первой валюты" )
        bot.register_next_step_handler(message, reply_to_user)

    elif (message.text == "евро"):
        quote = "EUR"
        bot.send_message(message.chat.id, text="Введите количество первой валюты" )
        bot.register_next_step_handler(message, reply_to_user)
    elif (message.text == "доллар"):
        quote = "USD"
        bot.send_message(message.chat.id, text="Введите количество первой валюты" )
        bot.register_next_step_handler(message, reply_to_user)

    elif (message.text == "Вернуться в главное меню"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        button1 = types.KeyboardButton("Что ты умеешь?")
        button2 = types.KeyboardButton("Начать работу")
        markup.add(button1, button2)
        bot.send_message(message.chat.id, text="Вы вернулись в главное меню", reply_markup=markup)
    else:
        bot.send_message(message.chat.id, text="На такую команду я не запрограммирован. Попробуйте ещё раз")


def reply_to_user(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    amount = message.text
    r = requests.get(f'https://min-api.cryptocompare.com/data/price?fsym={base}&tsyms={quote}')
    total_quote = json.loads(r.content)[quote] * int(amount)
    bot.send_message(message.chat.id, text=f'{amount} {base} = {total_quote} {quote}', reply_markup=markup)
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Доллар")
    btn2 = types.KeyboardButton("Рубль")
    btn3 = types.KeyboardButton("Евро")
    back = types.KeyboardButton("Вернуться в главное меню")
    markup.add(btn1, btn2, btn3, back)
    bot.send_message(message.chat.id, text="Имя Валюты, цену которой вы хотите узнать?", reply_markup=markup)



bot.polling(none_stop=True)