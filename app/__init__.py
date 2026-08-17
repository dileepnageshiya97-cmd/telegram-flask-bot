import asyncio
from flask import Flask, request, jsonify
from telegram import Update
from app.config import Config
from app.models import db
from app.bot import create_bot_app
from app.web.routes import web_bp

ptb_app = None

def create_app():
    global ptb_app
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    with app.app_context():
        db.create_all()

    app.register_blueprint(web_bp)

    ptb_app = create_bot_app(app.config['BOT_TOKEN'], app.config['BASE_URL'])

    @app.route("/webhook", methods=["POST"])
    def telegram_webhook():
        if request.method == "POST":
            async def process():
                async with ptb_app:
                    update = Update.de_json(request.get_json(force=True), ptb_app.bot)
                    await ptb_app.process_update(update)

            asyncio.run(process())
            return jsonify({"status": "ok"}), 200

    with app.app_context():
        auto_setup_webhook(app)

    return app

def auto_setup_webhook(app):
    base_url = app.config['BASE_URL']
    bot_token = app.config['BOT_TOKEN']

    if base_url and "your-app-name" not in base_url and "YOUR_BOT_TOKEN" not in bot_token:
        webhook_url = f"{base_url.rstrip('/')}/webhook"
        
        async def set_url():
            async with ptb_app:
                await ptb_app.bot.set_webhook(url=webhook_url)

        asyncio.run(set_url())
        print(f"==========================================")
        print(f"AUTOMATIC WEBHOOK REGISTERED TO: {webhook_url}")
        print(f"==========================================")