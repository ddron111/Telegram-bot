from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import os

TOKEN = os.environ[8049438960:AAG6Est_6lu_ciwa8wfq3MIymP4jWGeHwpM]
ADMIN_ID = int(os.environ[5663694168])

async def forward_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text

    message_info = f"Сообщение от @{user.username} (ID: {user.id}):\n\n{text}"
    await context.bot.send_message(chat_id=ADMIN_ID, text=message_info)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_message))

print("Бот запущен...")
app.run_polling()
