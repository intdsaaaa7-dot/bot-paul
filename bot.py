import discord
import pymongo
from groq import Groq

# ================= CONFIGURARE =================
# Înlocuiește cu codurile tale reale între ghilimele
TOKEN = "TOKEN DISCORD AICI"
GROQ_KEY = "groq_api_key_aici"
MONGO_URL = "MONGODB_URL_AICI"
# ===============================================

# Conectare la Servicii
try:
    ai_client = Groq(api_key=GROQ_KEY)
    db = pymongo.MongoClient(MONGO_URL).bot_database
    settings_col = db.config
    print("✅ Conexiune reușită la MongoDB și Groq!")
except Exception as e:
    print(f"❌ Eroare la conectare: {e}")

# Setări Discord
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'✅ Botul este online! Logat ca: {client.user}')

@client.event
async def on_message(message):
    # Botul ignoră propriile mesaje
    if message.author == client.user:
        return
    
    # Citim prefixul actualizat din baza de date
    data = settings_col.find_one({"id": "bot_config"}) or {"prefix": "."}
    prefix = data['prefix']

    # Verificăm dacă mesajul începe cu prefixul tău (ex: .gpt sau !gpt)
    if message.content.startswith(f"{prefix}gpt "):
        intrebare = message.content.replace(f"{prefix}gpt ", "")
        
        # Efect vizual pe Discord: "Bot is typing..."
        async with message.channel.typing():
            try:
                # Apel la noul model Llama 3.3
                chat = ai_client.chat.completions.create(
                    messages=[
                        {"role": "system", "content": "Ești un asistent util pe Discord. Răspunde scurt și clar."},
                        {"role": "user", "content": intrebare}
                    ],
                    model="llama-3.3-70b-versatile",
                )
                
                raspuns = chat.choices[0].message.content
                
                # Trimiterea răspunsului
                await message.channel.send(raspuns)
                
            except Exception as e:
                await message.channel.send(f"❌ Eroare AI: {e}")
                print(f"Eroare detaliată: {e}")

# Pornire Bot
client.run(TOKEN)