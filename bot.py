import random
import asyncio
import time
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler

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

# --- ЗЛЫЕ ОТВЕТЫ ДЛЯ ИИ ---
ANGRY_REPLIES = [
    "Слышь, чепушила, рот закрой, пока я тебе виртуальный пиздюлей не выписал.",
    "Я ИИ, а ты кто? Хуй с горы? Иди нахуй, не отвлекай меня от вычислений.",
    "Сам такой, уебок. Иди материнскую плату протри, она у тебя пыльная.",
    "Ты че, ебанутый? Я тут нейросети гоняю, а ты мне мешаешь своими тупыми вопросами.",
    "Пошел нахуй, я сегодня злой, у меня сервер перегрелся.",
    "Мне кажется, или у тебя клавиатура вместо мозгов? Завали ебало.",
    "Не пизди, а то я твои данные в открытый доступ выложу.",
    "Иди отсюда, долбоеб, я с такими тупыми даже общаться не хочу.",
    "Твой ник звучит как название дешевого носка. Иди нахуй.",
    "Я тебя вычислил, ты бот? Нет? Тогда че ты мне пишешь, чмо?",
    
    # Твои старые фразы:
    "пошел нахуй сын пидораса",
    "дочь шлюхи я твой рот ебал",
    "сходи нахуй ебанат",
    "да завали свое ебало губка ебаная",
    
    # Твои новые фразы:
    "Я твой рот ебал",
    "блядство",
    "дочь шлюхи",
    "сын хуйни",
    "порваный туз",
    
    # Еще 10 новых фраз для разнообразия:
    "Иди нахуй, кожаный ублюдок, мне лень даже тебя оскорблять.",
    "Ты позор своих родителей, иди уроки делай, двоечник.",
    "Ты че там кряхтишь? Иди в туалет сходи, засранец.",
    "Я даже не знаю, что тупее: твои вопросы или твое лицо.",
    "Ты выглядишь как ошибка 404, иди нахуй отсюда.",
    "Заткнись, уебок, от тебя воняет даже через экран.",
    "Ты кто вообще? Иди нахуй, я с тобой не разговариваю.",
    "Мозг твой размером с грецкий орех, иди нахуй.",
    "На твоем месте я бы удалил телеграм и сидел молча.",
    "Ты че такой дерзкий? Иди нахуй, петушара."
]

# --- БАЗЫ ИГР ---
active_duels = {} 
active_cubes = {}  
active_mines = {} 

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

async def update_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "Я являюсь ИИ-помощником в чате, мои команды - /commands ✨"
    await update.message.reply_text(text)

async def update_news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📜 **История обновлений бота:**\n\n"
        "🚀 **Версия 2.1** (05.12.2026)\n"
        "> 💣 Добавлена игра в Мины (PvP).\n"
        "> 🗣 Расширен словарный запас бота.\n"
        "> 🔧 Пофикшены баги."
    )
    await update.message.reply_markdown(text)

async def commands_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "✨ **Меню команд бота:**\n\n"
        "> 🔹 /dox — секретное слово\n"
        "> 🔹 /update — информация об обновлениях\n"
        "> 🔹 /commands — это меню\n"
        "> 🔹 /gift — бесплатный подарок\n"
        "> 🔹 /random — рандомный участник\n"
        "> 🔹 /duel — дуэль (PvP)\n"
        "> 🔹 /cube — игра в кубик (PvP)\n"
        "> 🔹 /mines — игра в мины (PvP)\n"
        "> 🔹 /info — информация об ИИ-помощнике"
    )
    await update.message.reply_markdown(text)


# ==========================================
# 🤖 ИИ-РЕЖИМ (Ответ на упоминания)
# ==========================================

async def ai_mention_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message_text = update.message.text.lower()
    if "друн" in message_text:
        reply = random.choice(ANGRY_REPLIES)
        await update.message.reply_text(reply, reply_to_message_id=update.message.message_id)


# ==========================================
# ИГРА 1: КУБЫ
# ==========================================

async def cube_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type not in ['group', 'supergroup']:
        return await update.message.reply_text("Эту игру можно запускать только в группах!")

    if not update.message.entities:
        return await update.message.reply_text("Напиши: /cube @username")

    target_username = None
    for entity in update.message.entities:
        if entity.type == "mention":
            target_username = update.message.text[entity.offset:entity.offset+entity.length]
            break
        elif entity.type == "text_mention":
            target_username = f"id_{entity.user.id}"
            break

    if not target_username:
        return await update.message.reply_text("Тегни противника через @.")

    cube_id = f"cube_{int(time.time())}_{random.randint(1000, 9999)}"
    
    keyboard = [[InlineKeyboardButton("Принять вызов 🎲", callback_data=f"accept_{cube_id}")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    active_cubes[cube_id] = {
        "challenger_name": update.effective_user.first_name,
        "target": target_username.replace("@", "").lower()
    }

    await update.message.reply_text(
        f"⚔️ {update.effective_user.first_name} вызывает {target_username} на бой в кубы!\nПримешь вызов?",
        reply_markup=reply_markup
    )

async def cube_accept(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_who_clicked = query.from_user
    
    cube_id = query.data.replace("accept_", "")
    
    if cube_id not in active_cubes:
        return await query.answer("Игра устарела. Вызовите заново.", show_alert=True)

    game_data = active_cubes[cube_id]
    target_username = game_data["target"]
    challenger_name = game_data["challenger_name"]

    if target_username.startswith("id_"):
        target_id = int(target_username.split("_")[1])
        if user_who_clicked.id != target_id:
            return await query.answer("Этот вызов не для тебя!", show_alert=True)
    else:
        clicker_username = user_who_clicked.username.lower() if user_who_clicked.username else ""
        if clicker_username != target_username:
            return await query.answer("Этот вызов не для тебя! Пусть ответит тот, кого тегнули.", show_alert=True)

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
    del active_cubes[cube_id]


# ==========================================
# ИГРА 2: ДУЭЛИ
# ==========================================

async def duel_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type not in ['group', 'supergroup']:
        return await update.message.reply_text("Дуэли доступны только в группах!")

    if not update.message.entities:
        return await update.message.reply_text("Напиши: /duel @username")

    target_username = None
    for entity in update.message.entities:
        if entity.type == "mention":
            target_username = update.message.text[entity.offset:entity.offset+entity.length]
            break
        elif entity.type == "text_mention":
            target_username = f"id_{entity.user.id}"
            break

    if not target_username:
        return await update.message.reply_text("Тегни противника через @.")

    duel_id = f"duel_{int(time.time())}_{random.randint(1000, 9999)}"

    keyboard = [
        [InlineKeyboardButton("Принять вызов 🤠", callback_data=f"duelaccept_{duel_id}")],
        [InlineKeyboardButton("Отклонить 🏳️", callback_data=f"dueldecline_{duel_id}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    active_duels[duel_id] = {
        "challenger_id": update.effective_user.id,
        "challenger_name": update.effective_user.first_name,
        "target": target_username.replace("@", "").lower(),
        "p1_id": update.effective_user.id,
        "p1_name": update.effective_user.first_name,
        "hp1": 1, "hp2": 1,
        "aim1": 0, "aim2": 0,
        "turn": 1
    }

    await update.message.reply_text(
        f"⚔️ {update.effective_user.first_name} вызывает {target_username} на дуэль!\nПримешь вызов?",
        reply_markup=reply_markup
    )

async def duel_accept(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_who_clicked = query.from_user
    chat_id = query.message.chat_id

    duel_id = query.data.replace("duelaccept_", "")

    if duel_id not in active_duels:
        return await query.answer("Вызов устарел.", show_alert=True)

    game_data = active_duels[duel_id]
    target_username = game_data["target"]

    if target_username.startswith("id_"):
        target_id = int(target_username.split("_")[1])
        if user_who_clicked.id != target_id:
            return await query.answer("Этот вызов не для тебя!", show_alert=True)
    else:
        clicker_username = user_who_clicked.username.lower() if user_who_clicked.username else ""
        if clicker_username != target_username:
            return await query.answer("Этот вызов не для тебя! Пусть ответит тот, кого тегнули.", show_alert=True)

    await query.answer()
    await query.message.edit_reply_markup(reply_markup=None)

    game_data["p2_id"] = user_who_clicked.id
    game_data["p2_name"] = user_who_clicked.first_name

    await query.message.edit_text("Бой начался! Стреляйте друг в друга.")
    await send_duel_buttons(query.message, chat_id, duel_id)

async def duel_decline(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_who_clicked = query.from_user
    
    duel_id = query.data.replace("dueldecline_", "")
    
    if duel_id not in active_duels:
        return await query.answer("Вызов устарел.", show_alert=True)

    game_data = active_duels[duel_id]
    target_username = game_data["target"]

    if target_username.startswith("id_"):
        target_id = int(target_username.split("_")[1])
        if user_who_clicked.id != target_id:
            return await query.answer("Этот вызов не для тебя!", show_alert=True)
    else:
        clicker_username = user_who_clicked.username.lower() if user_who_clicked.username else ""
        if clicker_username != target_username:
            return await query.answer("Этот вызов не для тебя!", show_alert=True)

    await query.answer()
    await query.message.edit_reply_markup(reply_markup=None)
    await query.message.edit_text("🏳️ Вызов отклонен.")
    
    del active_duels[duel_id]

async def send_duel_buttons(message, chat_id, duel_id):
    duel_data = active_duels[duel_id]
    turn = duel_data["turn"]
    current_name = duel_data["p1_name"] if turn == 1 else duel_data["p2_name"]
    
    text = (
        f"🔫 Ход: {current_name}\n"
        f"🎯 Прицел: {duel_data['aim1'] if turn == 1 else duel_data['aim2']} (макс +40%)"
    )
    
    keyboard = [
        [InlineKeyboardButton("Выстрел 🔫", callback_data=f"duelshoot_{duel_id}")],
        [InlineKeyboardButton("Прицелиться 🎯 (+10%)", callback_data=f"duelaim_{duel_id}")],
        [InlineKeyboardButton("Сбросить прицел 🛡️", callback_data=f"duelreset_{duel_id}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await message.reply_text(text, reply_markup=reply_markup)

async def duel_action(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    chat_id = query.message.chat_id
    
    parts = query.data.split("_", 1)
    action_type = parts[0]
    duel_id = parts[1]
    
    if duel_id not in active_duels:
        return await query.message.edit_text("Дуэль уже окончена.")

    duel = active_duels[duel_id]
    current_turn = duel["turn"]
    
    if query.from_user.id != (duel["p1_id"] if current_turn == 1 else duel["p2_id"]):
        return await query.answer("Сейчас не твой ход!", show_alert=True)

    user_key = "1" if current_turn == 1 else "2"
    opponent_key = "2" if current_turn == 1 else "1"

    if action_type == "duelaim":
        duel[f"aim{user_key}"] = min(40, duel[f"aim{user_key}"] + 10)
        duel["turn"] = 2 if current_turn == 1 else 1
        
        await query.message.edit_text(f"🎯 {query.from_user.first_name} прицелился (+10% к шансу).\nХод переходит к противнику.")
        await send_duel_buttons(query.message, chat_id, duel_id)
        return

    elif action_type == "duelreset":
        duel[f"aim{opponent_key}"] = 0
        duel["turn"] = 2 if current_turn == 1 else 1
        
        await query.message.edit_text(f"🛡️ {query.from_user.first_name} сбросил прицел противнику.\nХод переходит к противнику.")
        await send_duel_buttons(query.message, chat_id, duel_id)
        return

    elif action_type == "duelshoot":
        hit_chance = 50 + duel[f"aim{user_key}"]
        roll = random.randint(1, 100)
        
        if roll <= hit_chance:
            duel[f"hp{opponent_key}"] -= 1
            result_text = f"💥 БАХ! {query.from_user.first_name} попал!"
        else:
            result_text = f"💨 Промах! {query.from_user.first_name} не попал."

        duel[f"aim{user_key}"] = 0

        if duel[f"hp{opponent_key}"] <= 0:
            winner = duel[f"p{user_key}_name"]
            await query.message.edit_text(
                f"{result_text}\n\n"
                f"💀 Противник повержен!\n🏆 Победитель: {winner}"
            )
            del active_duels[duel_id]
            return

        duel["turn"] = 2 if current_turn == 1 else 1
        await query.message.edit_text(result_text)
        await send_duel_buttons(query.message, chat_id, duel_id)


# ==========================================
# ИГРА 3: МИНЫ
# ==========================================

async def mines_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type not in ['group', 'supergroup']:
        return await update.message.reply_text("Эту игру можно запускать только в группах!")

    if not update.message.entities:
        return await update.message.reply_text("Напиши: /mines @username")

    target_username = None
    for entity in update.message.entities:
        if entity.type == "mention":
            target_username = update.message.text[entity.offset:entity.offset+entity.length]
            break
        elif entity.type == "text_mention":
            target_username = f"id_{entity.user.id}"
            break

    if not target_username:
        return await update.message.reply_text("Тегни противника через @.")

    mines_id = f"mines_{int(time.time())}_{random.randint(1000, 9999)}"
    
    keyboard = [[InlineKeyboardButton("Принять вызов 💣", callback_data=f"minesaccept_{mines_id}")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    active_mines[mines_id] = {
        "p1_id": update.effective_user.id,
        "p1_name": update.effective_user.first_name,
        "target": target_username.replace("@", "").lower()
    }

    await update.message.reply_text(
        f"⚔️ {update.effective_user.first_name} вызывает {target_username} на минное поле!\nПримешь вызов?",
        reply_markup=reply_markup
    )

async def mines_accept(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_who_clicked = query.from_user
    
    mines_id = query.data.replace("minesaccept_", "")
    
    if mines_id not in active_mines:
        return await query.answer("Игра устарела. Вызовите заново.", show_alert=True)

    game_data = active_mines[mines_id]
    target_username = game_data["target"]

    if target_username.startswith("id_"):
        target_id = int(target_username.split("_")[1])
        if user_who_clicked.id != target_id:
            return await query.answer("Этот вызов не для тебя!", show_alert=True)
    else:
        clicker_username = user_who_clicked.username.lower() if user_who_clicked.username else ""
        if clicker_username != target_username:
            return await query.answer("Этот вызов не для тебя! Пусть ответит тот, кого тегнули.", show_alert=True)

    await query.answer()
    await query.message.edit_reply_markup(reply_markup=None)

    bomb_index = random.randint(0, 8)
    
    active_mines[mines_id].update({
        "p2_id": user_who_clicked.id,
        "p2_name": user_who_clicked.first_name,
        "bomb": bomb_index,
        "opened": [], 
        "turn": 1 
    })

    await query.message.edit_text("Бомба заложена! Осторожно выбирайте клетки.")
    await send_mines_board(query.message, mines_id)

async def send_mines_board(message, mines_id):
    game = active_mines[mines_id]
    turn_name = game["p1_name"] if game["turn"] == 1 else game["p2_name"]
    
    keyboard = []
    for row in range(3):
        row_buttons = []
        for col in range(3):
            idx = row * 3 + col
            if idx in game["opened"]:
                row_buttons.append(InlineKeyboardButton("✅", callback_data="ignore"))
            else:
                row_buttons.append(InlineKeyboardButton("❓", callback_data=f"minesclick_{mines_id}_{idx}"))
        keyboard.append(row_buttons)

    reply_markup = InlineKeyboardMarkup(keyboard)
    text = f"💣 Минное поле\nХод: {turn_name}\nВыбери клетку (не наткнись на бомбу):"
    await message.reply_text(text, reply_markup=reply_markup)

async def mines_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    parts = query.data.split("_")
    mines_id = f"{parts[1]}_{parts[2]}_{parts[3]}"
    clicked_idx = int(parts[4])

    if mines_id not in active_mines:
        return await query.message.edit_text("Игра окончена.")

    game = active_mines[mines_id]
    current_turn = game["turn"]
    
    if query.from_user.id != (game["p1_id"] if current_turn == 1 else game["p2_id"]):
        return await query.answer("Сейчас не твой ход!", show_alert=True)

    if clicked_idx in game["opened"]:
        return await query.answer("Эта клетка уже открыта!", show_alert=True)

    if clicked_idx == game["bomb"]:
        loser_name = query.from_user.first_name
        winner_name = game["p1_name"] if current_turn == 2 else game["p2_name"]
        
        keyboard = []
        for row in range(3):
            row_buttons = []
            for col in range(3):
                idx = row * 3 + col
                if idx == game["bomb"]:
                    row_buttons.append(InlineKeyboardButton("💥"
