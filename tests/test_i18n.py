import asyncio
import unittest

from aiogram.methods import AnswerCallbackQuery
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

    def test_english_reply_keyboard_input_maps_back(self):
        self.assertEqual(canonical_menu_text("🛒 Buy Server"), "🛒 خرید سرور")
        self.assertEqual(canonical_menu_text("🌐 Change Language"), "🌐 تغییر زبان")


if __name__ == "__main__":
    unittest.main()
