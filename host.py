import telebot
from telebot import types

# Replace with your Bot Token
BOT_TOKEN = "8125423466:AAGGwc2powy7jcGYr1zCuPJBa8Wz0PHc2KY"
bot = telebot.TeleBot(BOT_TOKEN)

# /start command
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    username = message.from_user.username
    name = message.from_user.first_name

    welcome_text = f"""
👋 Welcome, {name or 'User'}!

🆔 Your User ID: {user_id}
🔗 Username: @{username if username else 'No username'}
📌 Your Status: Free User
📂 Files Uploaded: 0 / 3

🤖 Host & run Python (.py) or JS (.js) scripts.
📦 Upload single scripts or .zip archives.

👇 Use buttons or type commands.
"""

    # Inline Keyboard
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("📤 Upload File", callback_data="upload"))
    keyboard.add(types.InlineKeyboardButton("📂 Check Files", callback_data="files"))
    keyboard.add(types.InlineKeyboardButton("⚡ Bot Speed", callback_data="speed"))
    keyboard.add(types.InlineKeyboardButton("📊 Statistics", callback_data="stats"))
    keyboard.add(types.InlineKeyboardButton("📢 Updates Channel", url="https://t.me/yourchannel"))
    keyboard.add(types.InlineKeyboardButton("📞 Contact Owner", url="https://t.me/yourusername"))

    bot.send_message(message.chat.id, welcome_text, reply_markup=keyboard)

# Handle button presses
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "upload":
        bot.answer_callback_query(call.id, "Upload feature coming soon.")
    elif call.data == "files":
        bot.answer_callback_query(call.id, "No files uploaded yet.")
    elif call.data == "speed":
        bot.answer_callback_query(call.id, "Bot is running smoothly ⚡")
    elif call.data == "stats":
        bot.answer_callback_query(call.id, "You are a Free User. 0/3 uploads used.")

# Run bot
print("Bot is running...")
bot.infinity_polling()
