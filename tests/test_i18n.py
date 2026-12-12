import asyncio
import os
import tempfile
import unittest

import aiosqlite

from aiogram.methods import AnswerCallbackQuery, SendMessage
import bot as bot_module
from bot import UserLanguageRequestMiddleware

from i18n import (
    LANG_EN,
    LANG_FA,
    canonical_menu_text,
    get_current_language,
    reset_current_language,
    set_current_language,
    translate_text,
)


class LocalizationTests(unittest.TestCase):
    def test_language_context_is_scoped(self):
        token = set_current_language(LANG_EN)
        try:
            self.assertEqual(get_current_language(), LANG_EN)
        finally:
            reset_current_language(token)
        self.assertEqual(get_current_language(), LANG_FA)

    def test_customer_menu_translation(self):
        self.assertEqual(translate_text("🛒 خرید سرور", LANG_EN), "🛒 Buy Server")
        self.assertEqual(translate_text("🖥 سرورهای من", LANG_EN), "🖥 My Servers")

    def test_purchase_flow_translation(self):
        self.assertEqual(
            translate_text("📦 پلن موردنظر را انتخاب کنید (قیمت ماهانه زنده است):", LANG_EN),
            "📦 Choose a plan (live monthly pricing):",
        )
        self.assertEqual(
            translate_text("❌ این پلن در حال حاضر موجود نیست یا موجودی آن قابل تأیید نیست. از دکمه همگام‌سازی موجودی استفاده کنید.", LANG_EN),
            "❌ This plan is currently unavailable or its availability could not be verified. Please sync availability and try again.",
        )

    def test_dynamic_values_are_preserved(self):
        source = "سرویس‌دهنده: Hetzner\nدیتاسنتر: fsn1\nپلن: CX22"
        translated = translate_text(source, LANG_EN)
        self.assertIn("Provider: Hetzner", translated)
        self.assertIn("Datacenter: fsn1", translated)
        self.assertIn("CX22", translated)


    def test_callback_alert_uses_selected_language(self):
        async def run_test():
            token = set_current_language(LANG_EN)
            try:
                method = AnswerCallbackQuery(
                    callback_query_id="test-callback",
                    text="دسترسی ندارید",
                )

                async def fake_request(bot, outgoing_method):
                    return outgoing_method

                result = await UserLanguageRequestMiddleware()(fake_request, None, method)
                self.assertEqual(result.text, "Access denied")
            finally:
                reset_current_language(token)

        asyncio.run(run_test())


    def test_admin_destination_stays_persian(self):
        async def run_test():
            previous_admins = bot_module.ADMIN_IDS
            bot_module.ADMIN_IDS = [987654321]
            token = set_current_language(LANG_EN)
            try:
                method = SendMessage(chat_id=987654321, text="دسترسی ندارید")

                async def fake_request(bot, outgoing_method):
                    return outgoing_method

                result = await UserLanguageRequestMiddleware()(fake_request, None, method)
                self.assertEqual(result.text, "دسترسی ندارید")
            finally:
                bot_module.ADMIN_IDS = previous_admins
                reset_current_language(token)

        asyncio.run(run_test())

    def test_inline_callback_data_is_preserved(self):
        async def run_test():
            from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

            previous_admins = bot_module.ADMIN_IDS
            previous_db = bot_module.DB_PATH
            fd, db_path = tempfile.mkstemp()
            os.close(fd)
            bot_module.ADMIN_IDS = []
            bot_module.DB_PATH = db_path
            token = set_current_language(LANG_FA)
            try:
                async with aiosqlite.connect(db_path) as db:
                    await db.execute("CREATE TABLE users (telegram_id INTEGER PRIMARY KEY, language TEXT)")
                    await db.execute("INSERT INTO users(telegram_id, language) VALUES(987654321, 'en')")
                    await db.commit()
                markup = InlineKeyboardMarkup(inline_keyboard=[[
                    InlineKeyboardButton(text="🔙 بازگشت", callback_data="stable_callback")
                ]])
                method = SendMessage(chat_id=987654321, text="دسترسی ندارید", reply_markup=markup)

                async def fake_request(bot, outgoing_method):
                    return outgoing_method

                result = await UserLanguageRequestMiddleware()(fake_request, None, method)
                button = result.reply_markup.inline_keyboard[0][0]
                self.assertEqual(result.text, "Access denied")
                self.assertEqual(button.text, "🔙 Back")
                self.assertEqual(button.callback_data, "stable_callback")
            finally:
                bot_module.ADMIN_IDS = previous_admins
                bot_module.DB_PATH = previous_db
                reset_current_language(token)
                os.unlink(db_path)

        asyncio.run(run_test())

    def test_english_reply_keyboard_input_maps_back(self):
        self.assertEqual(canonical_menu_text("🛒 Buy Server"), "🛒 خرید سرور")
        self.assertEqual(canonical_menu_text("🌐 Change Language"), "🌐 تغییر زبان")


if __name__ == "__main__":
    unittest.main()
