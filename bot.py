from collections import defaultdict
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

user_tracker = defaultdict(lambda: defaultdict(lambda: {"last_text": "", "repeat_count": 0, "warn_count": 0, "username": ""}))

# 1. Commands Responses
async def dslist_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "commands list ✅️\n\n"
        "/mod1 🔴online mod menu🔴\n\n"
        "⚪️Features⚪️\n"
        "1-change name [use ~ before typing name for gold name]\n"
        "2-fix xp on 909090\n\n"
        "/mod2 🟢second online mod menu🟢\n\n"
        "⚪️Features⚪️\n"
        "1-change name with dev help to color your name in lobby only [after match]\n\n"
        "2-xp picker [0 to 999999]\n\n"
        "/mod3 🔵offline mini mod menu🔵\n\n"
        "⚪️Features⚪️\n"
        "1-MEGA EXPLOSION [WORKING]🟢\n\n"
        "2-NO DROWN [BETA]🔴\n\n"
        "3-ROCKET ENGINE [WORKING]🟢\n\n"
        "4-SUPERMODE + GRANADES [80% WORKING]🟡\n\n"
        "5-SUPERMODE + NO-RELOAD [80% WORKING]🟡\n\n"
        "6-ENTER OBJECT V1 [BETA]🟡\n\n"
        "7-BOAT WHEELS [CANCELED]🔴\n\n"
        "8-VEHICLE SELECTOR FOR MISSLES [WORKING] [ALL CARS ON IT]🟢🟡\n\n\n"
        "⭕️Advice⭕️\n\n"
        "if your apk not installed or you got kicked by this mod use VPhoneOS with custom rom must be android 10 and up and android 15 and less for 9 or 8 or 7 i didn't test them so try your luck with it"
    )
    await update.message.reply_text(text)

async def mod1_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "Link for 🔴online mod menu🔴\n\n"
        "https://www.mediafire.com/file/ldga870mb8qoga1/Payback_2_online_BY_DYNAMIC_TM.apk/file"
    )
    await update.message.reply_text(text)

async def mod2_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "Link for 🟢second online mod men🟢\n\n"
        "https://www.mediafire.com/file/qf3rf76t3ysnsmw/Payback_2_online_BY_DYNAMIC_TM%252828%2529.apk/file"
    )
    await update.message.reply_text(text)

async def mod3_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "Link for 🔵Offline mod menu🔵\n\n"
        "https://www.mediafire.com/file/vilkigwzoaiabz9/Payback%25C2%25B2_OFFLINE_BY_DYNAMIC_TM%2528119%2529.apk/file"
    )
    await update.message.reply_text(text)

# 2. Spam Detection
async def handle_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    chat_id = update.effective_chat.id
    user_id = update.effective_user.id
    username = update.effective_user.username or ""
    current_text = update.message.text.strip()

    data = user_tracker[chat_id][user_id]
    data["username"] = username.lower()

    if current_text == data["last_text"]:
        data["repeat_count"] += 1
    else:
        data["last_text"] = current_text
        data["repeat_count"] = 1
        return

    if data["repeat_count"] == 3:
        data["warn_count"] += 1
        data["repeat_count"] = 0
        data["last_text"] = ""

        warn_number = data["warn_count"]
        await update.message.reply_text(
            f"⭕️warning: {warn_number}/3⭕️\n"
            f"Dear {update.effective_user.mention_html()}, please do not send duplicate messages!",
            parse_mode="HTML"
        )

# 3. Reset Warnings
async def unwarn_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    if not context.args:
        await update.message.reply_text("❌ Please specify a username after the command, example:\n`/unwarned @username`", parse_mode="Markdown")
        return

    target_username = context.args[0].replace("@", "").lower()
    found = False

    for uid, udata in user_tracker[chat_id].items():
        if udata["username"] == target_username:
            udata["warn_count"] = 0
            udata["repeat_count"] = 0
            udata["last_text"] = ""
            found = True
            await update.message.reply_text(f"✅ All warnings for user @{target_username} have been reset successfully!")
            break

    if not found:
        await update.message.reply_text(f"⚠️ No warning records found for user @{target_username}")

if __name__ == '__main__':
    # التوكين الجديد المحدث
    TOKEN = "8850851312:AAHxfwUw8uUfZcUZIdWn-N6PH0CmkoZQSjk"

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("dslist", dslist_command))
    app.add_handler(CommandHandler("DSlist", dslist_command))
    app.add_handler(CommandHandler("mod1", mod1_command))
    app.add_handler(CommandHandler("mod2", mod2_command))
    app.add_handler(CommandHandler("mod3", mod3_command))
    app.add_handler(CommandHandler("unwarned", unwarn_command))

    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_messages))

    app.run_polling()
