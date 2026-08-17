from telegram.ext import Application, CommandHandler, MessageHandler, filters
from app.bot.handlers import start_command, help_command, echo_handler

def create_bot_app(bot_token: str, base_url: str) -> Application:
    ptb_app = Application.builder().token(bot_token).build()
    ptb_app.bot_data["base_url"] = base_url

    ptb_app.add_handler(CommandHandler("start", start_command))
    ptb_app.add_handler(CommandHandler("help", help_command))
    ptb_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo_handler))

    return ptb_app