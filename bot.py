import random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Вставь сюда свой НОВЫЙ токен (после перевыпуска в BotFather)
TOKEN = "9237266531:AAGlKjgorJduGUOraQlFtDs9-1JK2GNt0aQ"

# Список слов для команды /random
RANDOM_WORDS = [
    "друн", "меллстрой", "Traur", "верпис", "мабойка", "сарказм", 
    "химари", "октябрьский", "кожихова", "романтика", "плохой", 
    "онлокер", "фембой", "танкист", "говножопа", "безмолвный", 
    "Максим #лапатый", "Виталик спецский", "мефчик", "философ Xtrack", 
    "Unkiplug", "Подхватила Туберкулёз"
]

# --- КОМАНДЫ ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "Я виртуальный Ассистент чата Общения 3.0 // разработчик бота - @shawosh ✨"
    await update.message.reply_text(text)

async def dox(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("пошел нахуй")

async def random_word(update: Update, context: ContextTypes.DEFAULT_TYPE):
    word = random.choice(RANDOM_WORDS)
    await update.message.reply_text(word)

async def gift(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "Скоро будет добавлена система получения подарков за активность, следите за новостями 🎁"
    await update.message.reply_text(text)

async def news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "Разработчик бота - @shawosh // новости публикуются в чате 📰"
    await update.message.reply_text(text)

async def easter_egg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "нет никакой пасхалки, вас наебали"
    await update.message.reply_text(text)

async def duels(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "в разработке ⚔️"
    await update.message.reply_text(text)

async def dice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "в разработке 🎲"
    await update.message.reply_text(text)

async def update_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🚀 **Обновление 1.1 / 04.12.2026**\n\n"
        "✨ Добавлены новые команды.\n"
        "🎨 Изменен дизайн."
    )
    await update.message.reply_markdown(text)

async def commands_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "Вот список команд, которые я умею:\n\n"
        "🔹 /dox — секретное слово.\n"
        "🔹 /новости — информация о боте.\n"
        "🔹 /команды — показывает список команд.\n"
        "🔹 /подарок — бесплатный подарок\n"
        "🔹 /пасхалка — секретное слово.\n"
        "🔹 /random — рандомный участник чата.\n"
        "🔹 /дуэли — игра в дуэли (pvp)\n"
        "🔹 /кубы — игра в кубик (pvp)\n"
        "🔹 /инфо — информация об обновлениях."
    )
    await update.message.reply_text(text)

# --- ЗАПУСК БОТА ---

def main():
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("dox", dox))
    app.add_handler(CommandHandler("random", random_word))
    app.add_handler(CommandHandler("подарок", gift))
    app.add_handler(CommandHandler("новости", news))
    app.add_handler(CommandHandler("пасхалка", easter_egg))
    app.add_handler(CommandHandler("дуэли", duels))
    app.add_handler(CommandHandler("кубы", dice))
    app.add_handler(CommandHandler("команды", commands_list))
    app.add_handler(CommandHandler("инфо", update_info))
    
    app.run_polling()

if __name__ == "__main__":
    main()
