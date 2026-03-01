import telebot
import requests
import time
from telebot import types

# Token-nao
TOKEN = "8752007496:AAFAowvwlz_QBH17ahKAh_qo802avyb2osA"
bot = telebot.TeleBot(TOKEN)

MARKETS = ['EURUSD-OTC', 'GBPUSD-OTC', 'BTC-USD', 'ETH-USD']

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btns = [types.KeyboardButton(m) for m in MARKETS]
    markup.add(*btns)
    bot.send_message(message.chat.id, "Market OTC vonona. Misafidiana iray:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text in MARKETS)
def signal(message):
    symbol = message.text
    bot.reply_to(message, f"Mikaroka signal ho an'ny {symbol}...")
    time.sleep(1)
    query = symbol.replace('-OTC', '=X') if 'USD' in symbol else symbol
    try:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{query}?interval=1m&range=1d"
        r = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
        price = r.json()['chart']['result'][0]['meta']['regularMarketPrice']
        # Algorithm tsotra: Raha isa par ny farany dia CALL, raha tsia dia PUT
        action = "CALL 🔥" if int(str(price).replace('.', '')[-1]) % 2 == 0 else "PUT ❄️"
        bot.send_message(message.chat.id, f"✅ OTC SIGNAL!\n\nMarket: {symbol}\nAction: {action}\nPrice: {price}")
    except:
        bot.send_message(message.chat.id, "Miala tsiny, sahirana ny rafitra. Andramo afaka fotoana fohy.")

if __name__ == "__main__":
    bot.polling(none_stop=True)
