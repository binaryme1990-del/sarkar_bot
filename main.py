import telebot
import requests
import os

TOKEN = os.environ.get("TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot Online\n\nCommands:\n/forex - EUR/USD\n/crypto - BTC\n/otc - OTC")

@bot.message_handler(commands=['forex'])
def forex(message):
    try:
        url = "https://api.binance.com/api/v3/ticker/price?symbol=EURUSDT"
        r = requests.get(url, timeout=10).json()
        price = float(r['price'])
        bot.reply_to(message, f"FOREX EUR/USD\nPrice: {price}")
    except Exception as e:
        bot.reply_to(message, f"Error: {e}")

@bot.message_handler(commands=['crypto'])
def crypto(message):
    try:
        url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
        r = requests.get(url, timeout=10).json()
        price = float(r['price'])
        bot.reply_to(message, f"CRYPTO BTC/USDT\nPrice: {price}")
    except Exception as e:
        bot.reply_to(message, f"Error: {e}")

@bot.message_handler(commands=['otc'])
def otc(message):
    try:
        url = "https://api.binance.com/api/v3/klines?symbol=EURUSDT&interval=1m&limit=2"
        r = requests.get(url, timeout=10).json()
        last_close = float(r[1][4])
        last_open = float(r[1][1])
        direction = "UP" if last_close > last_open else "DOWN"
        bot.reply_to(message, f"OTC EUR/USD\nPrice: {last_close}\nDirection: {direction}\nTime: 1 Min")
    except Exception as e:
        bot.reply_to(message, f"Error: {e}")

print("Bot Started...")
bot.infinity_polling()