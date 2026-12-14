import os
import sys
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
import subprocess

# Ambil konfigurasi dari environment
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
# Di server/docker, biasanya run_agent.py ada di root atau folder tertentu
HERMES_RUNNER = os.getenv("HERMES_RUNNER", "run_agent.py")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text
    try:
        # Panggil proses Hermes
        result = subprocess.run(
            [sys.executable, HERMES_RUNNER, "--input", user_input],
            capture_output=True, text=True, timeout=30
        )
        reply = result.stdout.strip() if result.stdout else "Tidak ada respon dari Hermes."
    except Exception as e:
        reply = f"Error integrasi: {str(e)}"
    await update.message.reply_text(f"Hermes: {reply}")

if __name__ == '__main__':
    if not TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN belum diset.")
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    app.run_polling()
