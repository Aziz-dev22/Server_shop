# -*- coding: utf-8 -*-
"""Deterministic Persian/English localization for customer-facing Telegram UI."""

from contextvars import ContextVar

_CURRENT_LANGUAGE = ContextVar("telegram_user_language", default="fa")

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
    "❌ لغو عملیات": "❌ Cancel operation",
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

ENGLISH_TEXT_REPLACEMENTS = {
    "❌ لغو عملیات": "❌ Cancel operation",
    "لغو": "Cancel",
    "عملیات فعالی برای لغو وجود ندارد.": "There is no active operation to cancel.",
    "❌ عملیات لغو شد. به منوی اصلی برگشتید.": "❌ Operation cancelled. You are back at the main menu.",
    "🌐 کدام سرویس‌دهنده را می‌خواهید؟": "🌐 Which provider would you like to use?",
    "📍 یک دیتاسنتر انتخاب کنید:": "📍 Choose a datacenter:",
    "📦 پلن موردنظر را انتخاب کنید (قیمت ماهانه زنده است):": "📦 Choose a plan (live monthly pricing):",
    "💿 سیستم‌عامل را انتخاب کنید:": "💿 Choose an operating system:",
    "🧾 خلاصه سفارش:": "🧾 Order summary:",
    "سرویس‌دهنده:": "Provider:",
    "دیتاسنتر:": "Datacenter:",
    "پلن:": "Plan:",
    "قیمت ماهانه:": "Monthly price:",
    "آیا تایید می‌کنید؟": "Do you confirm?",
    "🌐 IPv6: خاموش": "🌐 IPv6: Off",
    "🌐 IPv6: روشن": "🌐 IPv6: On",
    "فعال": "Enabled",
    "غیرفعال": "Disabled",
    "روشن": "On",
    "خاموش": "Off",
    "✅ خرید با کیف پول": "✅ Pay with wallet",
    "💳 پرداخت مستقیم یا ترکیبی با درگاه": "💳 Pay directly or use a gateway with wallet balance",
    "🔙 بازگشت به سیستم‌عامل‌ها": "🔙 Back to operating systems",
    "🔙 بازگشت به پلن‌ها": "🔙 Back to plans",
    "🔙 بازگشت به لوکیشن‌ها": "🔙 Back to locations",
    "🔄 همگام‌سازی موجودی": "🔄 Sync availability",
    "❌ این پلن در حال حاضر موجود نیست یا موجودی آن قابل تأیید نیست. از دکمه همگام‌سازی موجودی استفاده کنید.": "❌ This plan is currently unavailable or its availability could not be verified. Please sync availability and try again.",
    "اطلاعات خرید پیدا نشد. از منوی اصلی دوباره شروع کنید.": "Purchase information was not found. Please restart from the main menu.",
    "اتصال سرویس‌دهنده در دسترس نیست. از منوی اصلی دوباره شروع کنید.": "The provider connection is unavailable. Please restart from the main menu.",
    "❌ موجودی کیف پول کافی نیست.": "❌ Insufficient wallet balance.",
    "موجودی کیف پول کافی نیست": "Insufficient wallet balance",
    "⏳ در حال ساخت سرور شما... لطفاً چند لحظه صبر کنید.": "⏳ Your server is being created. Please wait a moment.",
    "❌ هیچ API فعال برای ساخت سرور پیدا نشد.": "❌ No active API is available to create the server.",
    "🖥 سرورهای من": "🖥 My Servers",
    "شما هنوز سروری خریداری نکرده‌اید.": "You have not purchased any servers yet.",
    "🖥 سرورهای شما": "🖥 Your servers",
    "برای مدیریت، یک سرور را انتخاب کنید:": "Select a server to manage it:",
    "یک سرور را برای مدیریت انتخاب کنید:": "Select a server to manage:",
    "▶️ روشن": "▶️ Start",
    "⏹ خاموش": "⏹ Stop",
    "🔄 ریبوت": "🔄 Reboot",
    "🔑 تغییر پسورد": "🔑 Change password",
    "🛠 نصب مجدد": "🛠 Reinstall",
    "🌐 تغییر IP / IPv6": "🌐 Change IP / IPv6",
    "⏳ تمدید": "⏳ Renew",
    "🗑 درخواست حذف": "🗑 Request deletion",
    "🗑 حذف سرور خودم": "🗑 Delete my server",
    "📊 نمایش زمان و حجم": "📊 View time and traffic",
    "🔙 بازگشت به فهرست": "🔙 Back to list",
    "سرور پیدا نشد یا دسترسی ندارید.": "Server not found or you do not have access.",
    "دسترسی ندارید": "Access denied",
    "دسترسی غیرمجاز": "Unauthorized access",
    "IPv6 ثبت نشده است.": "No IPv6 is registered.",
    "⚡ بررسی و اختصاص IPv6 از Hetzner": "⚡ Check and assign IPv6 from Hetzner",
    "در حال تخصیص IPv6…": "Assigning IPv6…",
    "تخصیص خودکار فعلاً فقط برای سرور Hetzner پشتیبانی می‌شود.": "Automatic assignment is currently supported only for Hetzner servers.",
    "مکان سرور از Hetzner دریافت نشد.": "The server location could not be retrieved from Hetzner.",
    "پاسخ IPv6 هتزنر ناقص بود.": "Hetzner returned an incomplete IPv6 response.",
    "بازگشت به سرور": "Back to server",
    "🛍 فروشگاه اکانت": "🛍 Account shop",
    "دسته‌بندی نامعتبر": "Invalid category",
    "دسته‌بندی پیدا نشد": "Category not found",
    "🔙 بازگشت به دسته‌بندی‌ها": "🔙 Back to categories",
    "محصول نامعتبر": "Invalid product",
    "محصول نامعتبر است.": "Invalid product.",
    "موجودی این محصول تمام شده است.": "This product is out of stock.",
    "🎁 خرید رایگان (مدیر)": "🎁 Free admin purchase",
    "💳 پرداخت ترکیبی یا با درگاه": "💳 Split payment or payment gateway",
    "💳 پرداخت ترکیبی / درگاه": "💳 Split payment / gateway",
    "📦 سفارش‌های دیجیتال من": "📦 My digital orders",
    "سفارش دیجیتالی ندارید.": "You have no digital orders.",
    "📦 سفارش‌های دیجیتال شما:": "📦 Your digital orders:",
    "سفارش نامعتبر است": "Invalid order",
    "اطلاعات تحویل در دسترس نیست": "Delivery information is unavailable",
    "خرید ثبت شد": "Purchase registered",
    "خطا در ثبت خرید؛ لطفاً دوباره تلاش کنید یا با پشتیبانی تماس بگیرید.": "Unable to record the purchase. Please try again or contact support.",
    "💰 کیف پول": "💰 Wallet",
    "➕ افزایش موجودی": "➕ Add funds",
    "روش شارژ را انتخاب کنید:": "Choose a deposit method:",
    "مبلغ مورد نظر برای شارژ را به دلار وارد کنید (مثلاً: 10 یا 10.5):": "Enter the amount to add in USD (e.g. 10 or 10.5):",
    "لطفاً یک عدد معتبر (مثلاً 10 یا 15.5) وارد کنید.": "Please enter a valid number (e.g. 10 or 15.5).",
    "💠 پرداخت خودکار ارزی (OxaPay)": "💠 Automatic crypto payment (OxaPay)",
    "💠 پرداخت خودکار ارزی (NOWPayments)": "💠 Automatic crypto payment (NOWPayments)",
    "🏦 واریز دستی (کارت/ولت)": "🏦 Manual deposit (card/wallet)",
    "💳 پرداخت": "💳 Payment",
    "ارز مورد نظر برای پرداخت را انتخاب کنید:": "Choose the payment currency:",
    "درگاه NOWPayments فعال نیست.": "NOWPayments gateway is not enabled.",
    "کد ارز نامعتبر است.": "Invalid currency code.",
    "بعد از پرداخت، ظرف چند دقیقه به‌صورت خودکار به کیف پول شما اضافه می‌شود.": "After payment, the funds will be added to your wallet automatically within a few minutes.",
    "مبلغ شارژ پیدا نشد یا منقضی شده است. لطفاً از کیف پول دوباره فرایند شارژ را شروع کنید.": "The deposit amount was not found or has expired. Please start the deposit process again from your wallet.",
    "🆘 پشتیبانی": "🆘 Support",
    "برای ارتباط با پشتیبانی از اطلاعات زیر استفاده کنید.": "Use the information below to contact support.",
    "پیام خود را برای تیم پشتیبانی بنویسید:": "Write your message to the support team:",
    "لطفاً متن پیام را ارسال کنید.": "Please send your message as text.",
    "سیستم تیکت در حال حاضر غیرفعال است.": "The ticket system is currently disabled.",
    "🔙 بازگشت": "🔙 Back",
    "👤 پروفایل": "👤 Profile",
    "👤 پروفایل شما": "👤 Your profile",
    "شناسه تلگرام:": "Telegram ID:",
    "نام:": "Name:",
    "موجودی:": "Balance:",
    "تعداد سرورها:": "Number of servers:",
    "📦 سفارش‌های من": "📦 My orders",
    "منوی اصلی:": "Main menu:",
    "🔙 بازگشت به منوی اصلی": "🔙 Back to main menu",
    "نامشخص": "Unknown",
    "پایان‌یافته": "Expired",
    "🟢 روشن": "🟢 Running",
    "🔴 خاموش": "🔴 Stopped",
    "⚪ نامشخص": "⚪ Unknown",
    "⏳ اخطار پایان مهلت سرور": "⏳ Server expiry warning",
    "⚠️ هشدار مصرف سرور": "⚠️ Server usage warning",
    "برای جلوگیری از خاموشی، تمدید کنید.": "Renew to avoid service shutdown.",
    "برای مشاهده جزئیات، هر مورد را انتخاب کنید:": "Select an item to view details:",
    "📊 آمار زمان و حجم سرور": "📊 Server time and traffic statistics",
    "🔄 همگام‌سازی": "🔄 Sync",
    "🔙 بازگشت به تنظیمات سرور": "🔙 Back to server settings",
    "اطلاعات سرور": "Server information",
    "شناسه نامعتبر است.": "Invalid ID.",
    "تخصیص IPv6 ناموفق بود": "IPv6 assignment failed",
    "این سرور IPv6 فعال ندارد. برای اختصاص Primary IPv6 از طریق API، ابتدا سرور را از پنل Hetzner خاموش کنید و دوباره تلاش کنید.": "This server has no active IPv6. To assign a Primary IPv6 through the API, first power off the server in the Hetzner console and try again.",
    "هنوز سفارشی ثبت نشده است.": "No orders have been placed yet.",
    "🧾 آخرین سفارش‌های فروشگاه:": "🧾 Latest store orders:",
    "💰 موجودی فعلی شما:": "💰 Your current balance:",
    "📦 موجودی محصولات:": "📦 Product stock:",
    "محصول فعالی ثبت نشده است.": "No active products are available.",
    "اطلاعات محصول شما:": "Your product information:",
    "برای تحویل با پشتیبانی در ارتباط باشید.": "Please contact support for delivery.",
    "مبلغ کسر شده:": "Amount charged:",
    "برای مدیریت سرور به بخش «سرورهای من» بروید.": "Go to “My Servers” to manage your server.",
    "⏳ باقی‌مانده:": "⏳ Remaining:",
    "📤 مصرف‌شده:": "📤 Used:",
    "📦 باقی‌مانده:": "📦 Remaining:",
    "⏱ سپری‌شده:": "⏱ Elapsed:",
    "حجم مصرف‌شده:": "Traffic used:",
    "حجم باقی‌مانده:": "Remaining traffic:",
    "زمان سپری‌شده:": "Time elapsed:",
    "زمان باقی‌مانده:": "Time remaining:",
    "IPv6:": "IPv6:",
    "Prefix:": "Prefix:",
    "Gateway:": "Gateway:",
    "روش:": "Method:",
    "وضعیت:": "Status:",
    "آی‌پی:": "IP address:",
    "ترافیک مصرفی:": "Traffic used:",
    "حجم مجاز:": "Included traffic:",
    "خطا در دریافت اطلاعات، دوباره تلاش کنید.": "Failed to retrieve information. Please try again.",
    "⚠️ فقط دقیقاً همین مبلغ و همین ارز را ارسال کنید.": "⚠️ Send exactly this amount in this currency only.",
    "این ارز در تنظیمات درگاه فعال نیست؛ دوباره انتخاب کنید.": "This currency is not enabled in the gateway settings. Please choose another one.",
    "توسط ادمین تنظیم نشده - لطفاً از پشتیبانی بپرسید": "Not configured by the administrator. Please contact support.",
    "مبلغ مورد نظر را به آدرس/کارت زیر واریز کنید و سپس عکس رسید را ارسال نمایید:": "Transfer the amount to the address/card below, then send a photo of the receipt:",
    "✅ درخواست شارژ ثبت شد و پس از تایید ادمین به کیف پول شما اضافه می‌شود.": "✅ Your deposit request has been submitted. The funds will be added after administrator approval.",
    "این درخواست قبلاً بررسی شده است.": "This request has already been reviewed.",
    "❌ درخواست شارژ کیف پول شما رد شد.": "❌ Your wallet deposit request was rejected.",
    "تیکت پیدا نشد": "Ticket not found",
    "لطفاً پاسخ را به صورت متن ارسال کنید.": "Please send your reply as text.",
    "در حال حاضر امکان خرید فعال نیست (هیچ اتصال سرویس‌دهنده‌ای توسط ادمین تنظیم نشده).": "Purchases are currently unavailable because no provider connection has been configured by the administrator.",
    "اتصال این سرویس‌دهنده در حال حاضر فعال نیست.": "This provider connection is currently disabled.",
    "در حال حاضر دیتاسنتری در دسترس نیست.": "No datacenters are currently available.",
    "در حال حاضر هیچ دیتاسنتری برای فروش فعال نیست.": "There are currently no datacenters enabled for sale.",
    "در حال حاضر پلنی برای این دیتاسنتر تعریف نشده است.": "No plans have been configured for this datacenter.",
    "هیچ API فعال هتزنری وجود ندارد": "There is no active Hetzner API key.",
    "استعلام قیمت/موجودی ناموفق بود؛ دوباره تلاش کنید.": "Unable to retrieve pricing or availability. Please try again.",
    "خطا در دریافت قیمت‌ها؛ دوباره تلاش کنید.": "Failed to retrieve prices. Please try again.",
    "موجودی به‌روزرسانی شد": "Availability updated",
    "به‌روزرسانی پیام انجام نشد؛ دوباره تلاش کنید.": "Could not update the message. Please try again.",
    "خطا در دریافت اطلاعات پلن": "Failed to retrieve plan information",
    "دریافت سیستم‌عامل‌ها ناموفق بود؛ دوباره تلاش کنید.": "Failed to retrieve operating systems. Please try again.",
    "متاسفانه قیمت این پلن در حال حاضر در دسترس نیست.": "Unfortunately, the price for this plan is currently unavailable.",
    "این گزینه فقط برای Hetzner پشتیبانی می‌شود.": "This option is supported only for Hetzner.",
    "آدرس عمومی سایت یا اطلاعات سفارش تنظیم نشده است.": "The public website address or order information has not been configured.",
    "روش پرداخت را در سایت انتخاب کنید؛ می‌توانید کل مبلغ را از درگاه بدهید یا موجودی کیف پول را کسر کرده و فقط مابه‌التفاوت را پرداخت کنید.": "Choose a payment method on the website. You can pay the full amount through the gateway or use your wallet balance and pay only the difference.",
    "ادامه پرداخت امن": "Continue to secure payment",
    "⏳ سفارش قبلی شما هنوز در حال پردازش است؛ لطفاً صبر کنید.": "⏳ Your previous order is still being processed. Please wait.",
    "💳 ادامه خرید با کیف پول + درگاه": "💳 Continue with wallet + payment gateway",
    "موجودی کیف پول شما برای پرداخت کامل کافی نیست. می‌توانید موجودی فعلی را کسر کرده و فقط مابه‌التفاوت را از زرین‌پال یا درگاه ارزی پرداخت کنید.": "Your wallet balance is not sufficient to pay the full amount. You can use your current balance and pay only the remaining amount through Zarinpal or a crypto gateway.",
    "❌ موجودی کیف پول کافی نیست. برای پرداخت ترکیبی، آدرس عمومی سایت را در تنظیمات PUBLIC_BASE_URL وارد کنید.": "❌ Insufficient wallet balance. To use split payment, set the public website address in PUBLIC_BASE_URL.",
    "لطفاً این اطلاعات را نگه دارید؛ ادمین سرور را به حساب شما متصل می‌کند.": "Please keep this information. The administrator will link the server to your account.",
    "✅ سرور شما با موفقیت ساخته شد!": "✅ Your server has been created successfully!",
    "🛍 فروشگاه اکانت\nدسته‌بندی‌ها حتی در صورت اتمام موجودی نیز نمایش داده می‌شوند:": "🛍 Account shop\nCategories remain visible even when they are out of stock:",
    "محصولات موجود:": "Available products:",
    "قیمت محصول معتبر نیست؛ با پشتیبانی تماس بگیرید.": "The product price is invalid. Please contact support.",
    "موجودی کیف پول کافی نیست؛ از گزینه پرداخت ترکیبی استفاده کنید.": "Insufficient wallet balance. Please use the split payment option.",
    "موجودی کیف پول تغییر کرده؛ دوباره تلاش کنید.": "Your wallet balance has changed. Please try again.",
    "پردازش خرید ناموفق بود؛ مبلغ به کیف پول برگشت داده شد.": "Purchase processing failed. The amount has been refunded to your wallet.",
    "خرید رایگان مدیر ثبت شد.": "Free administrator purchase recorded.",
    "این سرور متعلق به ادمین و محافظت‌شده است.": "This server belongs to the administrator and is protected.",
    "این سرور به علت پایان مهلت/حجم محدود شده است؛ فقط تمدید یا درخواست حذف مجاز است.": "This server is restricted because its time or traffic quota has expired. Only renewal or a deletion request is allowed.",
    "✅ دستور روشن کردن ارسال شد": "✅ Start command sent",
    "✅ دستور خاموش کردن ارسال شد": "✅ Stop command sent",
    "✅ دستور ریبوت ارسال شد": "✅ Reboot command sent",
    "سیستم‌عامل جدید را انتخاب کنید:": "Choose the new operating system:",
    "⚠️ درخواست حذف برای ادمین ارسال شد. سرور خاموش می‌ماند تا ادمین تأیید کند.": "⚠️ The deletion request has been sent to the administrator. The server will remain powered off until approved.",
    "⚠️ برای این سرور قبلاً درخواست حذف ثبت شده است.": "⚠️ A deletion request has already been submitted for this server.",
    "⚠️ بله، حذف دائمی سرور": "⚠️ Yes, permanently delete the server",
    "این سرور در انتظار تأیید حذف است؛ نصب مجدد تا تعیین تکلیف ادمین غیرفعال است.": "This server is awaiting deletion approval. Reinstallation is disabled until the administrator decides.",
    "این سرور به علت پایان مهلت یا حجم محدود شده است؛ فقط تمدید یا درخواست حذف مجاز است.": "This server is restricted because its time or traffic quota has expired. Only renewal or a deletion request is allowed.",
    "❌ شناسه سرور نامعتبر است. لطفاً منوی سرورها را دوباره باز کنید.": "❌ Invalid server ID. Please reopen the server menu.",
    "❌ دسترسی غیرمجاز": "❌ Unauthorized access",
    "❌ این سرور به علت پایان مهلت یا حجم محدود شده است؛ ابتدا آن را تمدید کنید.": "❌ This server is restricted because its time or traffic quota has expired. Please renew it first.",
    "❌ این قابلیت فقط برای سرورهای Hetzner در دسترس است.": "❌ This feature is available only for Hetzner servers.",
    "⚡ بررسی و اختصاص IPv6": "⚡ Check and assign IPv6",
    "🔁 تغییر IPv4": "🔁 Change IPv4",
    "از همین بخش می‌توانید IPv6 فعلی را بررسی کنید و در صورت نبود، درخواست اختصاص آن را بدهید.": "You can check the current IPv6 address here and request one if none is assigned.",
    "⚠️ تغییر IPv4 نیازمند خاموش بودن سرور است؛ برای اختصاص IPv6 جدید نیز ممکن است خاموش بودن سرور لازم باشد.": "⚠️ The server must be powered off to change IPv4. Assigning a new IPv6 may also require the server to be powered off.",
    "در حال پردازش درخواست تغییر IP…": "Processing your IP change request…",
    "❌ API مالک این سرور پیدا نشد؛ اگر API حذف شده باشد باید دوباره اضافه شود.": "❌ The API key associated with this server was not found. If it was deleted, please add it again.",
    "⏳ درخواست تغییر IP ارسال شد؛ در حال انجام عملیات با هتزنر هستم. لطفاً چند دقیقه صبر کنید…": "⏳ Your IP change request has been submitted. Hetzner is processing it. Please wait a few minutes…",
    "تغییر IP ناموفق بود": "IP change failed",
    "قیمت این سرور از پلن و قیمت‌گذاری هتزنر قابل تشخیص نیست. لطفاً نوع سرور و پلن فعال آن را در پنل مدیریت بررسی کنید.": "The price for this server cannot be determined from the Hetzner plan and pricing data. Please check the server type and active plan in the admin panel.",
    "🎟 وارد کردن کد تخفیف": "🎟 Enter discount code",
    "🎟 کد تخفیف را ارسال کنید؛ کد کمپین: CLOUD7": "🎟 Enter your discount code. Campaign code: CLOUD7",
    "کد تخفیف معتبر نیست. دوباره ارسال کنید.": "Invalid discount code. Please try again.",
    "قیمت تمدید این سرور مشخص نیست؛ لطفاً با پشتیبانی تماس بگیرید.": "The renewal price for this server is unknown. Please contact support.",
    "تاریخ انقضای سرور مشخص نیست؛ لطفاً با پشتیبانی تماس بگیرید.": "The server expiry date is unknown. Please contact support.",
    "اتصال API این سرور در دسترس نیست.": "The API connection for this server is unavailable.",
    "موجودی کیف پول تغییر کرده است؛ دوباره تلاش کنید.": "Your wallet balance has changed. Please try again.",
    "این تمدید قبلاً ثبت شده یا تراکنش تکراری است.": "This renewal has already been recorded or the transaction is a duplicate.",
    "سفارشی ثبت نشده است.": "No orders have been placed.",
    "📦 سفارش‌های اخیر شما:": "📦 Your recent orders:",
    "تنظیم IPv6 به‌روزرسانی شد.": "IPv6 settings updated.",
    "هتزنر IPv6 را ایجاد کرد اما اتصال آن به سرور تأیید نشد.": "Hetzner created the IPv6 address, but its assignment to the server could not be verified.",
    "سرور پیدا نشد.": "Server not found."
}

def normalize_language(value):
    value = str(value or "").lower().strip()
    return value if value in SUPPORTED_LANGUAGES else LANG_FA

def set_current_language(language):
    return _CURRENT_LANGUAGE.set(normalize_language(language))

def reset_current_language(token):
    _CURRENT_LANGUAGE.reset(token)

def get_current_language():
    return normalize_language(_CURRENT_LANGUAGE.get())

def tr(key, language=LANG_FA):
    language = normalize_language(language)
    return MESSAGES.get(key, {}).get(language, MESSAGES.get(key, {}).get(LANG_FA, key))

def menu_label(persian_label, language=LANG_FA):
    language = normalize_language(language)
    return MENU_TEXTS.get(persian_label, persian_label) if language == LANG_EN else persian_label

def canonical_menu_text(text):
    value = str(text or "").strip()
    if value in ENGLISH_MENU_TO_FA:
        return ENGLISH_MENU_TO_FA[value]
    reverse = {translated: source for source, translated in ENGLISH_TEXT_REPLACEMENTS.items()}
    return reverse.get(value, text)

def translate_text(text, language=None):
    """Translate known UI phrases while preserving dynamic values, IDs and API data."""
    if not isinstance(text, str):
        return text
    language = normalize_language(language or get_current_language())
    if language != LANG_EN:
        return text
    if text in ENGLISH_TEXT_REPLACEMENTS:
        return ENGLISH_TEXT_REPLACEMENTS[text]
    # Replace longest phrases first so short labels cannot corrupt longer messages.
    for source, target in sorted(ENGLISH_TEXT_REPLACEMENTS.items(), key=lambda item: len(item[0]), reverse=True):
        # Avoid replacing generic single words inside dynamic customer data.
        if len(source.strip()) >= 7 and source in text:
            text = text.replace(source, target)
    return text
