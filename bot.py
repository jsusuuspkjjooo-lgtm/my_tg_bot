import random
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler

# Вставь сюда свой токен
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
        "🔹 /news — информация о боте.\n"
        "🔹 /commands — показывает список команд.\n"
        "🔹 /gift — бесплатный подарок\n"
        "🔹 /easter_egg — секретное слово.\n"
        "🔹 /random — рандомный участник чата.\n"
        "🔹 /duels — игра в дуэли (pvp)\n"
        "🔹 /cube — игра в кубик (pvp)\n"
        "🔹 /info — информация об обновлениях."
    )
    await update.message.reply_text(text)


# --- ИГРА В КУБИК ---

async def cube_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Проверяем, что команду вызвали в группе
    if update.effective_chat.type not in ['group', 'supergroup']:
        await update.message.reply_text("Эту игру можно запускать только в групповых чатах!")
        return

    # Проверяем, что пользователь кого-то тегнул
    if not update.message.entities:
        await update.message.reply_text("Чтобы начать игру, напиши: /cube @username")
        return

    # Ищем упомянутого пользователя в сообщении
    target_user = None
    for entity in update.message.entities:
        if entity.type == "text_mention": # Если у человека нет юзернейма
            target_user = entity.user
            break
        elif entity.type == "mention": # Если есть @username
            username = update.message.text[entity.offset:entity.offset+entity.length]
            # Убираем @ и ищем в контексте
            # В PTB v20 сложно получить юзера по строке без базы, 
            # поэтому пока берем того, кого тегнули через @
            target_user = username 
            break

    if not target_user:
        await update.message.reply_text("Я не нашел такого пользователя. Тегни его через @.")
        return

    # Сохраняем данные игры в контекст (временная память)
    game_data = {
        "player1": update.effective_user.id,
        "player2": target_user if isinstance(target_user, int) else target_user, 
        "chat_id": update.effective_chat.id
    }

    # Создаем кнопку
    keyboard = [[InlineKeyboardButton("Принять вызов 🎲", callback_data="accept_cube")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    # Отправляем сообщение с кнопкой
    await update.message.reply_text(
        f"⚔️ {update.effective_user.first_name} вызывает на бой в кубы!\n"
        f"Примешь вызов?",
        reply_markup=reply_markup
    )

    # Запускаем таймер на 60 секунд (если не нажмут — игра отменится)
    async def timeout_game():
        await asyncio.sleep(60)
        try:
            await update.message.edit_reply_markup(reply_markup=None)
            await update.message.reply_text("⏳ Время вышло, никто не принял вызов.")
        except:
            pass

    # Запускаем таймер в фоне
    asyncio.create_task(timeout_game())


async def cube_accept(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer() # Убираем часики с кнопки

    # ВАЖНО: Для простоты мы не проверяем, кто именно нажал кнопку (любой из чата),
    # но в идеале нужно проверять, что нажал именно тот, кого тегнули.
    
    # Убираем кнопку
    await query.message.edit_reply_markup(reply_markup=None)
    
    chat_id = query.message.chat_id

    # Кидаем первый кубик
    await query.message.reply_text("🎲 Бросаю первый кубик...")
    msg1 = await context.bot.send_dice(chat_id=chat_id, emoji="🎲")
    score1 = msg1.dice.value
    
    await asyncio.sleep(3) # Ждем анимацию

    # Кидаем второй кубик
    await query.message.reply_text("🎲 Бросаю второй кубик...")
    msg2 = await context.bot.send_dice(chat_id=chat_id, emoji="🎲")
    score2 = msg2.dice.value
    
    await asyncio.sleep(3)

    # Объявляем результат
    result_text = (
        f"📊 Результаты:\n"
        f"Первый кубик: {score1}\n"
        f"Второй кубик: {score2}\n\n"
    )
    
    if score1 > score2:
        result_text += "🏆 Побеждает первый игрок!"
    elif score2 > score1:
        result_text += "🏆 Побеждает второй игрок!"
    else:
        result_text += "🤝 Ничья!"

    await query.message.reply_text(result_text)


# --- ЗАПУСК БОТА ---

def main():
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("dox", dox))
    app.add_handler(CommandHandler("random", random_word))
    app.add_handler(CommandHandler("gift", gift))
    app.add_handler(CommandHandler("news", news))
    app.add_handler(CommandHandler("easter_egg", easter_egg))
    app.add_handler(CommandHandler("duels", duels))
    app.add_handler(CommandHandler("commands", commands_list))
    app.add_handler(CommandHandler("info", update_info))
    
    # Обработчик команды /cube
    app.add_handler(CommandHandler("cube", cube_start))
    
    # Обработчик нажатия на кнопку "Принять"
    app.add_handler(CallbackQueryHandler(cube_accept, pattern="accept_cube"))
    
    app.run_polling()

if __name__ == "__main__":
    main()
