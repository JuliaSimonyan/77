
import secrets
import string
import html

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

main_markup = ReplyKeyboardMarkup(
    keyboard,
    resize_keyboard=True
)

settings_markup = ReplyKeyboardMarkup(
    settings_keyboard,
    resize_keyboard=True
)


# START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["waiting"] = False

    context.user_data.setdefault("password_length", 20)
    context.user_data.setdefault("symbol_count", 4)
    context.user_data.setdefault("number_count", 4)

    await update.message.reply_text(
        "Բարև՛ 😊 Ես քո գաղտնաբառերի բոտն եմ։\n\n"
        "🔐 Ես կօգնեմ ստեղծել անվտանգ գաղտնաբառեր։\n\n"
        "Ընտրիր գործողությունը։",
        reply_markup=main_markup
    )


# HELP
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "ℹ️ ՕԳՆՈՒԹՅՈՒՆ\n\n"
        "🔐 Սեղմիր «Ստեղծել գաղտնաբառ»։\n"
        "✍️ Մուտքագրիր բառ։\n"
        "⚙️ Կարգավորումներում ընտրիր գաղտնաբառի՝\n"
        "• Երկարությունը\n"
        "• Սիմվոլների քանակը\n"
        "• Թվերի քանակը\n\n"
        "❌ Չեղարկելու համար գրիր /cancel"
    )


# CANCEL
async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["waiting"] = False

    await update.message.reply_text(
        "❌ Գործողությունը չեղարկվեց։",
        reply_markup=main_markup
    )


# PASSWORD GENERATOR
def generate_password(word, length, symbol_count, number_count):

    letters = "".join(
        char for char in word if char.isalpha()
    )

    if not letters:
        raise ValueError("Մուտքագրիր տառեր պարունակող բառ։")

    if symbol_count + number_count >= length:
        raise ValueError(
            "Սիմվոլների և թվերի քանակը չափազանց մեծ է։"
        )

    symbols = "!@#$%&*?"
    numbers = string.digits
    random_letters = string.ascii_letters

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
        secrets.choice(random_letters)
        for _ in range(remaining)
    ]

    secrets.SystemRandom().shuffle(password_list)

    return "".join(password_list)


# MESSAGE HANDLER
async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text.strip()

    # MAIN MENU
    if text == "🏠 Գլխավոր մենյու":
        await start(update, context)
        return

    # CREATE PASSWORD
    if text == "🔐 Ստեղծել գաղտնաբառ":

        context.user_data["waiting"] = True

        await update.message.reply_text(
            "✍️ Մուտքագրիր քո բառը։\n\n"
            "Բառից կօգտագործվի մեկ տառ, "
            "իսկ մյուս տառերը կստեղծվեն պատահական։"
        )
        return

    # SETTINGS
    if text == "⚙️ Կարգավորումներ":

        context.user_data["waiting"] = False

        await update.message.reply_text(
            "⚙️ Ընտրիր գաղտնաբառի կարգավորումները։",
            reply_markup=settings_markup
        )
        return

    # HELP
    if text == "ℹ️ Օգնություն":
        await help_command(update, context)
        return

    # PASSWORD LENGTH
    length_options = {
        "🔢 12 նիշ": 12,
        "🔢 20 նիշ": 20,
        "🔢 32 նիշ": 32
    }

    if text in length_options:

        length = length_options[text]
        context.user_data["password_length"] = length

        await update.message.reply_text(
            f"✅ Գաղտնաբառի երկարությունը՝ {length} նիշ։"
        )
        return

    # NUMBER COUNT
    number_options = {
        "🔢 2 թիվ": 2,
        "🔢 4 թիվ": 4,
        "🔢 6 թիվ": 6,
        "🔢 8 թիվ": 8
    }

    if text in number_options:

        count = number_options[text]
        context.user_data["number_count"] = count

        await update.message.reply_text(
            f"✅ Ընտրված է {count} թիվ։"
        )
        return

    # SYMBOL COUNT
    symbol_options = {
        "🔣 2 սիմվոլ": 2,
        "🔣 4 սիմվոլ": 4,
        "🔣 6 սիմվոլ": 6,
        "🔣 8 սիմվոլ": 8
    }

    if text in symbol_options:

        count = symbol_options[text]
        context.user_data["symbol_count"] = count

        await update.message.reply_text(
            f"✅ Ընտրված է {count} սիմվոլ։"
        )
        return

    # WAITING FOR WORD
    if context.user_data.get("waiting"):

        word = text

        if not word or len(word) > 30:
            await update.message.reply_text(
                "❌ Մուտքագրիր 1-ից 30 նիշ։"
            )
            return

        length = context.user_data.get(
            "password_length", 20
        )

        symbol_count = context.user_data.get(
            "symbol_count", 4
        )

        number_count = context.user_data.get(
            "number_count", 4
        )

        try:

            password = generate_password(
                word,
                length,
                symbol_count,
                number_count
            )

        except ValueError as error:

            await update.message.reply_text(
                f"❌ {error}"
            )
            return

        context.user_data["waiting"] = False

        safe_password = html.escape(password)

        await update.message.reply_text(
            "🎉 Գաղտնաբառը պատրաստ է։\n\n"
            f"🔐 <code>{safe_password}</code>\n\n"
            f"📏 Երկարություն՝ {length} նիշ\n"
            f"🔣 Սիմվոլներ՝ {symbol_count}\n"
            f"🔢 Թվեր՝ {number_count}",
            parse_mode="HTML",
            reply_markup=main_markup
        )
        return

    # UNKNOWN MESSAGE
    await update.message.reply_text(
        "Ընտրիր գործողություն մենյուից։",
        reply_markup=main_markup
    )


# APPLICATION
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("cancel", cancel))

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        message
    )
)

print("🔐 Բոտը աշխատում է!")

app.run_polling()
