import os
from dotenv import load_dotenv
from telebot import TeleBot
from google import genai
from google.genai import types

from instructions import INSTRUCTIONS

load_dotenv()

TOKEN = os.getenv("TOKEN")
GEMINI_TOKEN = os.getenv("GEMINI_TOKEN")
MODEL = "gemini-helium"

if TOKEN == "":
    raise Exception("Токен не виставлено")

bot = TeleBot(TOKEN)


client = genai.Client(api_key=GEMINI_TOKEN)
CONFIGS = types.GenerateContentConfig(
    system_instruction=INSTRUCTIONS
)
chats = {}

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        text="Привіт я санта бот, я передам твої бажання Санті"
    )


def get_gemini_response(chat_id, message_text):
    if chat_id not in chats:
        chats[chat_id] = client.chats.create(model=MODEL, config=CONFIGS)

    print(f"Повідомлення передано {MODEL}")
    response = chats[chat_id].send_message(message_text)
    print("-"*100)

    return response.text



@bot.message_handler(content_types=["text"])
def on_text(message):
    
    chat_id = message.chat.id
    text = message.text

    if "хочу" in text.lower():
        response = "Добре, передам санті"
    else:
        response = get_gemini_response(chat_id, text)

    bot.send_message(chat_id, text=response)


print("Бот запущено")
bot.infinity_polling()