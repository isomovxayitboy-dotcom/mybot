import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8511868053:AAE88rDbRNH_Yx_ALeyJZZOkHvY6C7YLHOc"
ADMIN_ID = 123456789

bot = telebot.TeleBot(TOKEN)
user_data = {}

# START
@bot.message_handler(commands=['start'])
def start(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🍳 Pichoqlar", "🥘 Idishlar")
    markup.add("🔌 Texnika")

    bot.send_message(message.chat.id, "Assalomu alaykum!\nMahsulot tanlang:", reply_markup=markup)
    user_data[message.chat.id] = {}

# CATEGORY
@bot.message_handler(func=lambda m: m.text in ["🍳 Pichoqlar", "🥘 Idishlar", "🔌 Texnika"])
def category(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    if message.text == "🍳 Pichoqlar":
        markup.add("Oshxona pichog'i - 50 000 so'm")
    elif message.text == "🥘 Idishlar":
        markup.add("Qozon - 120 000 so'm")
    else:
        markup.add("Blender - 300 000 so'm")

    bot.send_message(message.chat.id, "Mahsulotni tanlang:", reply_markup=markup)

# PRODUCT
@bot.message_handler(func=lambda m: "so'm" in m.text)
def product(message):
    user_data[message.chat.id]['product'] = message.text

    bot.send_message(message.chat.id, "Ismingizni yozing:")

# NAME
@bot.message_handler(func=lambda m: m.chat.id in user_data and 'name' not in user_data[m.chat.id])
def name(message):
    user_data[message.chat.id]['name'] = message.text
    bot.send_message(message.chat.id, "Telefon raqamingizni yozing:")

# PHONE
@bot.message_handler(func=lambda m: m.chat.id in user_data and 'phone' not in user_data[m.chat.id])
def phone(message):
    user_data[message.chat.id]['phone'] = message.text
    bot.send_message(message.chat.id, "Manzilingizni yozing:")

# ADDRESS
@bot.message_handler(func=lambda m: m.chat.id in user_data and 'address' not in user_data[m.chat.id])
def address(message):
    user_data[message.chat.id]['address'] = message.text

    data = user_data[message.chat.id]

    text = f"""
🛒 YANGI BUYURTMA

📦 Mahsulot: {data['product']}
👤 Ism: {data['name']}
📞 Telefon: {data['phone']}
📍 Manzil: {data['address']}
    """

    bot.send_message(ADMIN_ID, text)
    bot.send_message(message.chat.id, "✅ Buyurtmangiz qabul qilindi!")

    user_data.pop(message.chat.id)

bot.infinity_polling()
