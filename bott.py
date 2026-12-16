
import secrets
import string

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = "8823191409:AAHMDO5GyO3R_U3msdT6Buf55_4QNCqnV8c"

keyboard = [
    ["🔐 Ստեղծել գաղտնաբառ"],
    ["⚙️ Կարգավորումներ", "ℹ️ Օգնություն"]
]


settings_keyboard = [
    ["🔢 12 նիշ", "🔢 20 նիշ"],
    ["🔢 32 նիշ"],
    ["🔣 2 սիմվոլ", "🔣 4 սիմվոլ"],
    ["🔣 6 սիմվոլ", "🔣 8 սիմվոլ"],
    ["🔢 2 թիվ", "🔢 4 թիվ"],
    ["🔢 6 թիվ", "🔢 8 թիվ"],
    ["🏠 Գլխավոր մենյու"]
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["waiting"] = False

    await update.message.reply_text(
        "Բարև՛ 😊 Ես քո գաղտնաբառերի բոտն եմ։\n"
        "Ընտրիր գործողությունը։",
        reply_markup=ReplyKeyboardMarkup(
            keyboard, resize_keyboard=True
        )
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔐 Սեղմիր ստեղծելու կոճակը և ստացիր գաղտնաբառ։"
    )

async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if text == "🔐 Ստեղծել գաղտնաբառ":
        context.user_data["waiting"] = True
        await update.message.reply_text("✍️ Մուտքագրիր քո բառը։")
        return

    if text == "⚙️ Կարգավորումներ":
        await update.message.reply_text(
            "Ընտրիր գաղտնաբառի երկարությունը։",
            reply_markup=ReplyKeyboardMarkup(
                settings_keyboard, resize_keyboard=True
            )
        )
        return

    if text == "ℹ️ Օգնություն":
        await help_command(update, context)
        return

    if text == "🏠 Գլխավոր մենյու":
        await start(update, context)
        return

    
    if text in [
        "🔢 2 թիվ",
        "🔢 4 թիվ",
        "🔢 6 թիվ",
        "🔢 8 թիվ"
    ]:
        count = int(text.split()[1])
        context.user_data["number_count"] = count

        await update.message.reply_text(
            f"✅ Ընտրված է {count} թիվ։"
        )
        return

    if text in [
        "🔣 2 սիմվոլ",
        "🔣 4 սիմվոլ",
        "🔣 6 սիմվոլ",
        "🔣 8 սիմվոլ"
    ]:
        count = int(text.split()[1])
        context.user_data["symbol_count"] = count

        await update.message.reply_text(
            f"✅ Ընտրված է {count} սիմվոլ։"
        )
        return


   
    if context.user_data.get("waiting"):

        word = text.strip()

        if not word or len(word) > 30:
            await update.message.reply_text(
                "❌ Մուտքագրիր 1-ից 30 նիշ։"
            )
            return

        letters = ''.join(
            char for char in word if char.isalpha()
        )

        if not letters:
            await update.message.reply_text(
                "❌ Գրիր տառեր պարունակող բառ։"
            )
            return

        length = context.user_data.get("password_length", 20)
        symbol_count = context.user_data.get("symbol_count", 4)
        number_count = context.user_data.get("number_count", 4)

        if symbol_count + number_count > length - 1:
            await update.message.reply_text(
                "❌ Սիմվոլների և թվերի քանակը շատ մեծ է։"
            )
            return

        symbols = "!@#$%&*?"
        numbers = "0123456789"

        password_list = [
            secrets.choice(letters)
        ]

        password_list += [
            secrets.choice(symbols)
            for _ in range(symbol_count)
        ]

        password_list += [
            secrets.choice(numbers)
            for _ in range(number_count)
        ]

        remaining = length - len(password_list)

        password_list += [
            secrets.choice(letters)
            for _ in range(remaining)
        ]

        secrets.SystemRandom().shuffle(password_list)

        password = ''.join(password_list)

        context.user_data["waiting"] = False

        await update.message.reply_text(
            "🎉 Գաղտնաբառը պատրաստ է։\n\n"
            f"🔐 `{password}`\n\n"
            f"🔣 Սիմվոլներ՝ {symbol_count}\n"
            f"🔢 Թվեր՝ {number_count}",
            parse_mode="Markdown"
        )
        return



    await update.message.reply_text(
        "Ընտրիր գործողություն մենյուից։"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(MessageHandler(
    filters.TEXT & ~filters.COMMAND, message
))

print("🔐 Բոտը աշխատում է!")

app.run_polling()
