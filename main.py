from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
from dotenv import load_dotenv
import os
#from agents.agent_telegram import agent_telegram
#from agents.workflow_agente import workflow_cvs_telegram
from agents.agent_calender import agent_calender

import logging

logging.basicConfig(level=logging.INFO)

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")


async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f'Oi {update.effective_user.first_name} tudo bem?, o que posso fazer por vc?')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f'bem vindo {update.effective_user.first_name} tudo bem?, o que posso fazer por vc?')


async def text_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.message.text
    response = agent_calender.run(message)
    response_text = response.content.split('</think>')[-1]

    if response_text=="":
        response_text = "Desculpe, não consegui entender sua solicitação."
    logging.info(f"Response from agent: {response.content}")
    await update.message.reply_text(response_text)

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("hello", hello))
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT, text_message))

    app.run_polling()

if __name__ == "__main__":
    main()

