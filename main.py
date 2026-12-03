import staypresent

# Пока оставь так, ссылку вставим на Шаге 4
PUBLIC_URL = "https://my-tg-bot-5h2g.onrender.com"

# Эта штука будет пинговать сайт каждые 4 минуты
staypresent.cron(PUBLIC_URL, interval=240)

# Запускаем самого бота
staypresent.run("bot.py")
