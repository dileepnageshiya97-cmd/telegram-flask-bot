from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ContextTypes
from app.models import db, User

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_info = update.effective_user
    base_url = context.bot_data.get("base_url", "")

    existing_user = User.query.filter_by(telegram_id=user_info.id).first()
    if not existing_user:
        new_user = User(
            telegram_id=user_info.id,
            username=user_info.username,
            first_name=user_info.first_name
        )
        db.session.add(new_user)
        db.session.commit()

    keyboard = [
        [InlineKeyboardButton("🚀 Open Mini Web App", web_app=WebAppInfo(url=base_url))]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        f"👋 Namaste {user_info.first_name}!\n\nAapka data SQLite database me register ho gaya hai.\nMini App kholne ke liye niche click karein:",
        reply_markup=reply_markup
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🆘 Assistance: Kisi bhi madad ke liye support contact karein.")

async def echo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🤖 Aapne likha: {update.message.text}")