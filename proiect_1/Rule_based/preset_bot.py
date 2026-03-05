from pathlib import Path
from rivescript import RiveScript

bot = RiveScript()
rules_dir = Path(__file__).resolve().parent / "rules"
bot.load_directory(str(rules_dir))
bot.sort_replies()

print("Bot: Salut, sunt un rule based chatbot.")

while True:
    userInput = input("user: ")

    if userInput.lower() == "exit":
        print("Bot: conversatie terminata")
        break

    reply = bot.reply("user", userInput)
    print("Bot:", reply)