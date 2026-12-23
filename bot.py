
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TEXTS = {
    "ru": {
        "welcome": "🌌 Добро пожаловать в NOVA VPN!\nТвой интернет. Твои правила.",
        "connect": "🚀 Подключение пока находится в разработке.",
        "plans": "💎 Тарифы NOVA VPN\n\nТестовая версия — бесплатно.",
        "profile": "👤 Твой профиль\nTelegram ID: {user_id}",
        "support": "💬 Поддержка: скоро появится.",
        "language": "🌍 Язык успешно изменён!",
        "back": "⬅️ Главное меню"
    },
    "en": {
        "welcome": "🌌 Welcome to NOVA VPN!\nYour internet. Your freedom.",
        "connect": "🚀 Connection is under development.",
        "plans": "💎 NOVA VPN plans\n\nDemo version — free.",
        "profile": "👤 Your profile\nTelegram ID: {user_id}",
        "support": "💬 Support coming soon.",
        "language": "🌍 Language changed!",
        "back": "⬅️ Main menu"
    }
}

def menu(lang):
    labels = {
        "ru": ["🚀 Подключить", "💎 Тарифы", "👤 Профиль", "🌍 Язык", "💬 Поддержка"],
        "en": ["🚀 Connect", "💎 Plans", "👤 Profile", "🌍 Language", "💬 Support"]
    }

    actions = ["connect", "plans", "profile", "language", "support"]

    buttons = [
        [InlineKeyboardButton(label, callback_data=action)]
        for label, action in zip(labels[lang], actions)
    ]

    return InlineKeyboardMarkup(buttons)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = context.user_data.get("lang", "ru")
    await update.message.reply_text(
        TEXTS[lang]["welcome"],
        reply_markup=menu(lang)
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    lang = context.user_data.get("lang", "ru")
    action = query.data

    if action == "language":
        lang = "en" if lang == "ru" else "ru"
        context.user_data["lang"] = lang
        message = TEXTS[lang]["language"]

    elif action == "profile":
        message = TEXTS[lang]["profile"].format(
            user_id=query.from_user.id
        )

    else:
        message = TEXTS[lang].get(
            action, "Coming soon"
        )

    await query.edit_message_text(
        message,
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton(
                TEXTS[lang]["back"],
                callback_data="home"
            )]
        ])
    )

async def home(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    lang = context.user_data.get("lang", "ru")
    await query.edit_message_text(
        TEXTS[lang]["welcome"],
        reply_markup=menu(lang)
    )

def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(home, pattern="^home$"))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()
