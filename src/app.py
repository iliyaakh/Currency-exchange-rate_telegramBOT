import base
import telebot
import currency_convertor as cc
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

bot = telebot.TeleBot(base.TOKEN)

def create_main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard = True)
    markup.add(KeyboardButton('/rate'), KeyboardButton('/amount'), KeyboardButton('/us'), KeyboardButton('/help'), KeyboardButton('/country'))
    return markup

@bot.message_handler(commands=['start'])
def send_messade(message):
    bot.send_message(message.chat.id,'welcom to our bot \n for help choose /help from menu', reply_markup = create_main_menu())

@bot.message_handler(commands=['help'])
def send_ma(mssage):
    bot.reply_to(mssage,'If you only want to get the exchange rate between two currencies, select the /rate from menu.' \
    ' However, if you want to convert an amount from the base currency to the target currency along with the exchange rate,' \
    ' select the /amount from menu.\nif you want to see all currencies with their countries select the /country from menu\n'
    'and if you want to know more about us , select /us from menu.')

@bot.message_handler(commands=['country'])
def send_m(message):
    bot.send_message(message.chat.id,cc.currencies_string)

@bot.message_handler(commands = ['us'])
def menu(message):
    key_markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = telebot.types.KeyboardButton('back')
    item2 = telebot.types.KeyboardButton('contact us')
    item3 = telebot.types.KeyboardButton('about us')
    key_markup.add(item1, item2, item3)
    bot.send_message(message.chat.id,'choose item', reply_markup = key_markup)


@bot.message_handler(commands=['rate'])
def convert_co1(message):
    msg = bot.send_message(message.chat.id, 'Enter base curremcy :')
    bot.register_next_step_handler(msg, get_base_currency1)

def get_base_currency1(message):
    global base_currency
    base_currency = message.text.upper()
    if base_currency not in cc.VALID_CURRENCIES:
        bot.reply_to(message,'base is Invalid currency code. Please use valid codes like USD, EUR, AUD, ...\n select /rate again\n' \
        'if you want to see all currencies with their countries select the /country from menu')
    else:
        msg = bot.send_message(message.chat.id, 'Enter target currency :')
        bot.register_next_step_handler(msg, get_target_currency1)

def get_target_currency1(message):
    global target_currency
    target_currency = message.text.upper()
    if target_currency not in cc.VALID_CURRENCIES:
        bot.reply_to(message,'target is Invalid currency code. Please use valid codes like USD, EUR, AUD, ...\n select /rate again\n' \
        'if you want to see all currencies with their countries select the /country from menu')
    else:
        rate = cc.get_rate(base_currency, target_currency)
        if rate is None:
            bot.send_message(message.chat.id,'Network error.\nselect /rate again')
        else:
            if rate < 0.01:
                bot.send_message(message.chat.id , f'rate {base_currency} to {target_currency} is {rate:.6f}')
            else:
                bot.send_message(message.chat.id , f'rate {base_currency} to {target_currency} is {rate:.2f}')

@bot.message_handler(commands=['amount'])
def convert_co2(message):
    msg = bot.send_message(message.chat.id, 'Enter base curremcy :')
    bot.register_next_step_handler(msg, get_base_currency2)

def get_base_currency2(message):
    global base_currency
    base_currency = message.text.upper()
    if base_currency not in cc.VALID_CURRENCIES:
        bot.reply_to(message,'base is Invalid currency code. Please use valid codes like USD, EUR, AUD, ...\nselect /amount again\n' \
        'if you want to see all currencies with their countries select the /country from menu')
    else:
        msg = bot.send_message(message.chat.id, 'Enter target currency :')
        bot.register_next_step_handler(msg, get_target_currency2)

def get_target_currency2(message):
    global target_currency
    target_currency = message.text.upper()
    if target_currency not in cc.VALID_CURRENCIES:
        bot.reply_to(message,'target is Invalid currency code. Please use valid codes like USD, EUR, AUD, ...\nselect /amount again\n' \
        'if you want to see all currencies with their countries select the /country from menu')
    else:
        global rate
        rate = cc.get_rate(base_currency, target_currency)
        if rate is None:
            bot.send_message(message.chat.id,'Network error.\nselect /amount again')
        else:
            if rate < 0.01:
                msg = bot.send_message(message.chat.id , f'rate {base_currency} to {target_currency} is {rate:.6f}\n Enter amount :')
            else:
                msg = bot.send_message(message.chat.id , f'rate {base_currency} to {target_currency} is {rate:.2f}\n Enter amount :')
            bot.register_next_step_handler(msg, get_amount)

def get_amount(message):
    try:
        global amount
        amount = float(message.text)
        if amount < 0:
            bot.send_message(message.chat.id, "Invalid amount! Please enter an amount more than 0 .\n select /amount again")
            return
        result = amount * rate
        if rate < 0.01:
            bot.send_message(message.chat.id, f'Converted Amount : {result:.6f} {target_currency}')
        else:
            bot.send_message(message.chat.id, f'Converted Amount : {result:.2f} {target_currency}')
    except ValueError:
        bot.send_message(message.chat.id,"Error: Please enter a valid number for amount.\n select /amount again")

@bot.message_handler(func = lambda message : True)
def handel_message(message):

    if message.text == 'about us':
        bot.reply_to(message, "You are using one of Iliya's bots. We aim to provide helpful tools for everyday use!")
        
    elif message.text == 'contact us':
        key_markup = telebot.types.InlineKeyboardMarkup(row_width = 1)
        botton1 = telebot.types.InlineKeyboardButton('Telegram', url = 'https://t.me/iliya_12344')
        botton2 = telebot.types.InlineKeyboardButton('Instagram', url = 'https://instagram.com/iliyakh177')
        key_markup.add(botton1, botton2)
        bot.send_message(message.chat.id,'Telegram : @iliya_12344 \n Instagram : @iliyakh177 \n Email : iliyakh660@gmail.com', reply_markup = key_markup)

    elif message.text == 'back':
        key_markup = telebot.types.ReplyKeyboardMarkup()
        bot.send_message(message.chat.id, ' back to menu', reply_markup = create_main_menu())

    else:
        bot.send_message(message.chat.id,"I didn't understand that. Please use the menu or type /help.")


if __name__ == '__main__':
    print('bot created')
    bot.infinity_polling()
