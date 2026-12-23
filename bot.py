
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TEXTS = {
    "ru": {
        "welcome": "🌌 NOVA VPN\nPERSONAL DASHBOARD\n\n"
                   "🪪 NOVA ID: NOVA-0001\n"
                   "💎 Тариф: Starter\n"
                   "📡 Статус: Не подключён\n\n"
                   "Выбери нужный раздел:",
        "connect": "🚀 Подключение\n\n"
                   "Функция находится в разработке.\n"
                   "Реальные серверы пока не подключены.",
        "profile": "👤 МОЙ ПРОФИЛЬ\n\n"
                   "🪪 NOVA ID: NOVA-0001\n"
                   "Telegram ID: {user_id}\n"
                   "💎 Тариф: Starter\n"
                   "📡 Статус: Не подключён",
        "plans": "💎 МОИ ТАРИФЫ\n\n"
                 "Starter — DEMO\n"
                 "Стоимость: бесплатно\n"
                 "Срок: демонстрационный\n\n"
                 "Реальные тарифы скоро появятся.",
        "keys": "🔑 МОИ КЛЮЧИ\n\n"
                "Пока у тебя нет VPN-ключей.\n"
                "Функция появится после запуска серверов.",
        "support": "🛟 ПОДДЕРЖКА\n\n"
                   "Поддержка NOVA VPN скоро появится.",
        "language": "🌍 Язык успешно изменён!",
        "back": "⬅️ Главное меню",
        "connect_btn": "🚀 Подключить",
        "profile_btn": "👤 Мой профиль",
        "plans_btn": "💎 Мои тарифы",
        "keys_btn": "🔑 Мои ключи",
        "language_btn": "🌍 Язык",
        "support_btn": "🛟 Поддержка",
    },
    "en": {
        "welcome": "🌌 NOVA VPN\nPERSONAL DASHBOARD\n\n"
                   "🪪 NOVA ID: NOVA-0001\n"
                   "💎 Plan: Starter\n"
                   "📡 Status: Disconnected\n\n"
                   "Choose a section:",
        "connect": "🚀 Connection\n\n"
                   "This feature is under development.\n"
                   "Real servers are not connected yet.",
        "profile": "👤 MY PROFILE\n\n"
                   "🪪 NOVA ID: NOVA-0001\n"
                   "Telegram ID: {user_id}\n"
                   "💎 Plan: Starter\n"
                   "📡 Status: Disconnected",
        "plans": "💎 MY PLANS\n\n"
                 "Starter — DEMO\n"
                 "Price: Free\n"
                 "Duration: Demo\n\n"
                 "Real plans coming soon.",
        "keys": "🔑 MY KEYS\n\n"
                "You don't have VPN keys yet.\n"
                "This feature will appear after server launch.",
        "support": "🛟 SUPPORT\n\n"
                   "NOVA VPN support is coming soon.",
        "language": "🌍 Language changed!",
        "back": "⬅️ Main menu",
        "connect_btn": "🚀 Connect",
        "profile_btn": "👤 My profile",
        "plans_btn": "💎 My plans",
        "keys_btn": "🔑 My keys",
        "language_btn": "🌍 Language",
        "support_btn": "🛟 Support",
    }
}


def menu(lang):
    t = TEXTS[lang]
    buttons = [
        [InlineKeyboardButton(t["connect_btn"], callback_data="connect")],
        [InlineKeyboardButton(t["profile_btn"], callback_data="profile")],
        [InlineKeyboardButton(t["plans_btn"], callback_data="plans")],
        [InlineKeyboardButton(t["keys_btn"], callback_data="keys")],
        [InlineKeyboardButton(t["language_btn"], callback_data="language")],
        [InlineKeyboardButton(t["support_btn"], callback_data="support")],
    ]
    return InlineKeyboardMarkup(buttons)


def back_menu(lang):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(TEXTS[lang]["back"], callback_data="home")]
    ])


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
        message = TEXTS[lang].get(action, "Coming soon")

    await query.edit_message_text(
        message,
        reply_markup=back_menu(lang)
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
