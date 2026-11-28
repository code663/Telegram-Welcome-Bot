
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        name = member.first_name

        photos = await context.bot.get_user_profile_photos(
            member.id, limit=1
        )

        caption = (
            f"🎉 Welcome {name}!\n\n"
            "❤️ Welcome to our group!\n"
            "✨ Enjoy your stay!"
        )

        if photos.total_count > 0:
            photo = photos.photos[0][-1].file_id
            await update.message.reply_photo(
                photo=photo, caption=caption
            )
        else:
            await update.message.reply_text(caption)

app = ApplicationBuilder().token(os.getenv("BOT_TOKEN")).build()
app.add_handler(
    MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome)
)
app.run_polling()
