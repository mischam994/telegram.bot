# -*- coding: utf-8 -*-
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

load_dotenv()  # загружает переменные из .env
TOKEN = os.getenv("TOKEN")

orders_file = "orders.txt"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я бот для заказа техники.\nНапишите название техники и ваши контакты."
    )

async def handle_order(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    with open(orders_file, "a", encoding="utf-8") as f:
        f.write(text + "\n")
    await update.message.reply_text("Спасибо! Ваша заявка принята.")

if __name__ == "__main__":
    if not TOKEN:
        print("Ошибка: токен не найден! Создайте .env с TOKEN=ваш_токен")
        exit(1)
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_order))
    print("Бот запущен...")
    app.run_polling()
