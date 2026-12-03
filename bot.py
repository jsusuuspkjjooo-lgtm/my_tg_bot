from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Вставь сюда свой токен
TOKEN = "9237266531:AAGlKjgorJduGUOraQlFtDs9-1JK2GNt0aQ"
DOX_TEXT = "пошел нахуй"

async def dox(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(DOX_TEXT)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("dox", dox))
    app.run_polling()

if __name__ == "__main__":
    main()
