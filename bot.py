import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, MenuButtonCommands

TOKEN = "8751488729:AAE_A6vxrsP1DNuqrg3sKvGv7BfdytYtAVY"
bot = telebot.TeleBot(TOKEN)

user_states = {}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    try:
        bot.set_chat_menu_button(
            chat_id=message.chat.id,
            menu_button=MenuButtonCommands(type='commands')
        )
    except Exception as e:
        print(f"Menu button error: {e}")

    welcome_text = (
        "🚀 <b>مرحب بك في بوت التداول التلقائي</b>\n"
        "_____________________________________\n\n"
        "🤖 <b>تنفيذ الصفقات تلقائيًا</b>\n\n"
        "✅ <b>متابعة السوق لحظة بلحظة</b>\n"
        "✅ <b>يعمل على السوق الحقيقي و OTC</b>\n"
        "✅ <b>يمكنك التشغيل بمضاعفات أو بدون مضاعفات</b>\n"
        "✅ <b>مناسب لجميع رؤوس الأموال</b>\n"
        "✅ <b>يعمل على الهاتف والكمبيوتر وجميع الأجهزة</b>\n"
        "✅ <b>تحديثات مستمرة</b>\n"
        "✅ <b>دعم فني بعد الاستلام</b>\n"
        "✅ <b>تشغيل سريع في دقائق</b>\n\n"
        "_____________________________________\n\n"
        "💎 <b>اختر من الأزرار بالأسفل للبدء:</b>"
    )

    markup = InlineKeyboardMarkup(row_width=2)
    
    # الصف الأول: زر "بدء البوت" وجنبه "تفعيل البوت"
    markup.add(
        InlineKeyboardButton("🚀 بدء البوت", callback_data="start_bot"),
        InlineKeyboardButton("⚡ تفعيل البوت", callback_data="activate_bot")
    )
    
    # الصف الثاني: قناتنا الرسمية
    markup.add(
        InlineKeyboardButton("📢 قناتنا الرسمية", url="https://t.me/VaultX_Trade")
    )
    
    # الصف الثالث: التواصل مع الادمن
    markup.add(
        InlineKeyboardButton("💬 للتواصل مع الادمن", url="https://t.me/VaultX_Tradee")
    )

    bot.send_message(message.chat.id, welcome_text, reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    bot.answer_callback_query(call.id)
    
    if call.data == "start_bot":
        # الرد عند الضغط على زر "بدء البوت"
        bot.send_message(
            call.message.chat.id,
            "🚀 <b>تم البدء بنجاح!</b>\n\n"
            "📈 <b>يرجى فتح منصة كوتكس (Quotex) للبدء في التداول واستقبال الإشارات.</b>",
            parse_mode="HTML"
        )
    elif call.data == "activate_bot":
        user_states[call.from_user.id] = "waiting_for_quotex_id"
        bot.send_message(
            call.message.chat.id, 
            "📌 <b>يرجى إرسال ID حساب كوتكس (Quotex) الخاص بك (يجب أن يكون 8 أرقام):</b>", 
            parse_mode="HTML"
        )

@bot.message_handler(func=lambda message: True)
def handle_text_messages(message):
    user_id = message.from_user.id
    
    if user_states.get(user_id) == "waiting_for_quotex_id":
        user_text = message.text.strip()
        
        if user_text.isdigit() and len(user_text) == 8:
            user_states[user_id] = None
            response_text = (
                "✅ <b>تم استلام الـ ID بنجاح!</b>\n\n"
                "📩 <b>يرجى مراسلة الادمن لاستخدام البوت وتفعيل حسابك نهائياً:</b>\n"
                "👉 <a href='https://t.me/VaultX_Tradee'>اضغط هنا للتواصل مع الادمن</a>"
            )
            bot.send_message(message.chat.id, response_text, parse_mode="HTML", disable_web_page_preview=True)
        else:
            bot.send_message(
                message.chat.id, 
                "❌ <b>خطأ! الآي دي غير صحيح.</b>\n"
                "⚠️ يجب أن يكون ID حساب كوتكس مكون من <b>8 أرقام بالضبط</b>.\n"
                "🔄 يرجى إرسال الـ ID مرة أخرى بشكل صحيح:", 
                parse_mode="HTML"
            )

print("Bot is running...")
bot.infinity_polling()