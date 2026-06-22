import os
import time
import telebot
from datetime import datetime

# Токен (можно оставить так, без переменной окружения, если не хочешь заморачиваться)
TOKEN = '8869931173:AAHZXvx5X4UrGpof2N1bVtuNz11ZqXK0VIo'
bot = telebot.TeleBot(TOKEN)

user_histories = {}
ARCHIVE_LIMIT = 50

def make_archive(chat_id, messages):
    header = f"📦 АРХИВ ЧАТА LiLU\nДата: {datetime.now().strftime('%d.%m.%Y %H:%M')}\n\n"
    body = ""
    for msg in messages[-50:]:
        role = "👤 Вы" if msg['role'] == 'user' else "🤖 LiLU"
        body += f"{role}: {msg['text']}\n"
    return header + body

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я LiLU — твой цифровой спутник. Задавай вопросы, я с тобой 😊")

@bot.message_handler(func=lambda msg: True)
def handle_message(message):
    chat_id = message.chat.id
    text = message.text

    if chat_id not in user_histories:
        user_histories[chat_id] = []

    user_histories[chat_id].append({'role': 'user', 'text': text, 'time': time.time()})

    reply = f"Ты сказал: {text}\n\n(Я пока учусь, но скоро стану умнее!)"
    bot.reply_to(message, reply)

    user_histories[chat_id].append({'role': 'assistant', 'text': reply, 'time': time.time()})

    if len(user_histories[chat_id]) >= ARCHIVE_LIMIT:
        archive_text = make_archive(chat_id, user_histories[chat_id])
        bot.send_message(chat_id, archive_text)
        user_histories[chat_id] = []

if __name__ == '__main__':
    print("Бот LiLU запущен...")
    bot.infinity_polling()
