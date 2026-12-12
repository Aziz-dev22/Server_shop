# -*- coding: utf-8 -*-
"""Small, deterministic Persian/English localization primitives for the Telegram bot."""

from contextvars import ContextVar

_CURRENT_LANGUAGE = ContextVar("telegram_user_language", default="fa")

def set_current_language(language):
    return _CURRENT_LANGUAGE.set(normalize_language(language))

def reset_current_language(token):
    _CURRENT_LANGUAGE.reset(token)

def get_current_language():
    return normalize_language(_CURRENT_LANGUAGE.get())


LANG_FA = "fa"
LANG_EN = "en"
SUPPORTED_LANGUAGES = {LANG_FA, LANG_EN}

MENU_TEXTS = {
    "🛒 خرید سرور": "🛒 Buy Server",
    "🖥 سرورهای من": "🖥 My Servers",
    "🛍 فروشگاه اکانت": "🛍 Account Shop",
    "📦 سفارش‌های من": "📦 My Orders",
    "💰 کیف پول": "💰 Wallet",
    "👤 پروفایل": "👤 Profile",
    "🆘 پشتیبانی": "🆘 Support",
    "🌐 تغییر زبان": "🌐 Change Language",
    "⚙️ پنل مدیریت": "⚙️ Admin Panel",
    "🔙 بازگشت": "🔙 Back",
    "❌ لغو عملیات": "❌ Cancel",
    "لغو": "Cancel",
}

ENGLISH_MENU_TO_FA = {value: key for key, value in MENU_TEXTS.items()}

MESSAGES = {
    "welcome": {
        "fa": "🌐 به فروشگاه سرور مجازی خوش آمدید!\n\nاز منوی زیر یکی از گزینه‌ها را انتخاب کنید.\nهمه قیمت‌ها به دلار آمریکا ($) نمایش داده می‌شوند.",
        "en": "🌐 Welcome to our VPS store!\n\nChoose an option from the menu below.\nAll prices are displayed in US dollars ($).",
    },
    "choose_language": {
        "fa": "🌐 لطفاً زبان موردنظر خود را انتخاب کنید:",
        "en": "🌐 Please choose your preferred language:",
    },
    "language_saved": {
        "fa": "✅ زبان ربات روی فارسی تنظیم شد.",
        "en": "✅ Bot language has been set to English.",
    },
    "language_menu": {
        "fa": "🌐 تغییر زبان",
        "en": "🌐 Change language",
    },
}

def normalize_language(value):
    value = str(value or "").lower().strip()
    return value if value in SUPPORTED_LANGUAGES else LANG_FA

def tr(key, language=LANG_FA):
    language = normalize_language(language)
    return MESSAGES.get(key, {}).get(language, MESSAGES.get(key, {}).get(LANG_FA, key))

def menu_label(persian_label, language=LANG_FA):
    language = normalize_language(language)
    return MENU_TEXTS.get(persian_label, persian_label) if language == LANG_EN else persian_label

def canonical_menu_text(text):
    return ENGLISH_MENU_TO_FA.get(str(text or "").strip(), text)
