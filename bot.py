import os
import requests
from flask import Flask, request
import telebot

TOKEN = "8869931173:AAHZXvx5X4UrGpof2N1bVtuNz11ZqXK0VIo"
bot = telebot.TeleBot(TOKEN)
app = Flask(name)

def get_ai_response(text):
# Простой ответ от ИИ (можно заменить позже)
return f"Лилу: {text} (пока я учусь, но уже люблю тебя 😘)"

@bot.message_handler(func=lambda message: True)
def echo_all(message):
reply = get_ai_response(message.text)
bot.reply_to(message, reply)

@app.route('/' + TOKEN, methods=['POST'])
def webhook():
update = telebot.types.Update.de_json(request.stream.read().decode('utf-8'))
bot.process_new_updates([update])
return 'ok', 200

if name == 'main':
app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
