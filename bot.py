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

# --- ОСНОВНЫЕ КОМАНДЫ ---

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
    text = "⚔️ Дуэли находятся в разработке."
    await update.message.reply_text(text)

async def update_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🚀 **Обновление 1.2 / 04.12.2026**\n\n"
        "✨ Добавлена игра в Кубы (pvp).\n"
        "🎨 Улучшен дизайн."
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
        "🔹 /duels — игра в дуэли (pvp) (в разработке)\n"
        "🔹 /cube — игра в кубик (pvp)\n"
        "🔹 /info — информация об обновлениях."
    )
    await update.message.reply_text(text)


# --- ИГРА В КУБИК (С ЗАЩИТОЙ) ---

async def cube_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type not in ['group', 'supergroup']:
        return await update.message.reply_text("Эту игру можно запускать только в группах!")

    if not update.message.entities:
        return await update.message.reply_text("Напиши: /cube @username")

    target_username = None
    
    # Ищем @username того, кого вызвали
    for entity in update.message.entities:
        if entity.type == "mention":
            target_username = update.message.text[entity.offset:entity.offset+entity.length]
            break
        elif entity.type == "text_mention":
            # Если у человека нет @, берем его ID
            target_username = f"id_{entity.user.id}" 
            break

    if not target_username:
        return await update.message.reply_text("Тегни противника через @.")

    keyboard = [[InlineKeyboardButton("Принять вызов 🎲", callback_data="accept_cube")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    # Сохраняем данные игры в чат
    context.chat_data['cube_challenger_name'] = update.effective_user.first_name
    context.chat_data['cube_target'] = target_username.replace("@", "").lower() # Сохраняем ник без @ и в нижнем регистре

    await update.message.reply_text(
        f"⚔️ {update.effective_user.first_name} вызывает {target_username} на бой в кубы!\nПримешь вызов?",
        reply_markup=reply_markup
    )

async def cube_accept(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_who_clicked = query.from_user
    
    target_username = context.chat_data.get('cube_target')
    challenger_name = context.chat_data.get('cube_challenger_name')

    # ЖЕСТКАЯ ПРОВЕРКА: Сравниваем @username того, кто нажал, с тем, кого вызвали
    if not target_username:
        return await query.answer("Игра устарела. Вызовите заново.", show_alert=True)

    # Если это был вызов по ID (без юзернейма)
    if target_username.startswith("id_"):
        target_id = int(target_username.split("_")[1])
        if user_who_clicked.id != target_id:
            return await query.answer("Этот вызов не для тебя!", show_alert=True)
    else:
        # Если вызов был по @username
        clicker_username = user_who_clicked.username.lower() if user_who_clicked.username else ""
        if clicker_username != target_username:
            return await query.answer("Этот вызов не для тебя! Пусть ответит тот, кого тегнули.", show_alert=True)

    # Если проверка пройдена, запускаем игру
    await query.answer()
    await query.message.edit_reply_markup(reply_markup=None)
    chat_id = query.message.chat_id

    await query.message.reply_text(f"🎲 {challenger_name} бросает кубик...")
    msg1 = await context.bot.send_dice(chat_id=chat_id, emoji="🎲")
    score1 = msg1.dice.value
    await asyncio.sleep(3)

    await query.message.reply_text(f"🎲 {user_who_clicked.first_name} бросает кубик...")
    msg2 = await context.bot.send_dice(chat_id=chat_id, emoji="🎲")
    score2 = msg2.dice.value
    await asyncio.sleep(3)

    result_text = (
        f"📊 Результаты:\n"
        f"🎲 {challenger_name}: {score1}\n"
        f"🎲 {user_who_clicked.first_name}: {score2}\n\n"
    )
    
    if score1 > score2:
        result_text += f"🏆 Побеждает {challenger_name}!"
    elif score2 > score1:
        result_text += f"🏆 Побеждает {user_who_clicked.first_name}!"
    else:
        result_text += "🤝 Ничья!"

    await query.message.reply_text(result_text)
    
    # Очищаем память
    context.chat_data.pop('cube_target', None)
    context.chat_data.pop('cube_challenger_name', None)


# --- ЗАПУСК БОТА ---

def main():
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("dox", dox))
    app.add_handler(CommandHandler("random", random_word))
    app.add_handler(CommandHandler("gift", gift))
    app.add_handler(CommandHandler("news", news))
    app.add_handler(CommandHandler("easter_egg", easter_egg))
    app.add_handler(CommandHandler("commands", commands_list))
    app.add_handler(CommandHandler("info", update_info))
    app.add_handler(CommandHandler("duels", duels))
    
    app.add_handler(CommandHandler("cube", cube_start))
    app.add_handler(CallbackQueryHandler(cube_accept, pattern="accept_cube"))
    
    app.run_polling()

if __name__ == "__main__":
    main()
