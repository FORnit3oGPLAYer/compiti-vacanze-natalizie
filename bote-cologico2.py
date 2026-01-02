import time
import discord
import random
import os
import math
from discord.ext import commands
# la variabile intents contiene i permessi al bot
intents = discord.Intents.default()

# abilita il permesso a leggere i contenuti dei messaggi
intents.message_content = True

# crea un bot e passa gli indents
bot = commands.Bot(command_prefix="$", intents=intents)
message = discord.Message

consigliplastica = [
    "Porta sempre con te una borraccia riutilizzabile invece di comprare bottiglie di plastica usa e getta.",
    "Rifiuta cannucce, posate e piatti di plastica nei bar/ristoranti — o usa alternative riutilizzabili in acciaio o bambù.",
    "Dì no ai sacchetti di plastica: porta borse riutilizzabili quando fai la spesa.",
    "Compra prodotti con imballaggio minimo o senza plastica"
]

consiglivetro = [
    "Scegli bottiglie, barattoli e contenitori in vetro quando possibile: soprattutto per bevande e alimenti, questo riduce l'uso di plastica.",
    "Dai una seconda vita a bottiglie e vasetti: usali in cucina per conservare alimenti, erbe, spezie, oppure come contenitori per oli, succhi o detersivi fai-da-te.",
    "In alcuni negozi o locali puoi trovare acqua o bevande in bottiglie di vetro che si restituiscono dopo l’uso per essere riempite di nuovo — questo riduce i rifiuti e la produzione"
]

consigliumido = [
    "Il modo migliore per riutilizzare l'umido è trasformarlo in compost, un fertilizzante naturale per piante e orto.",
    "Comprare solo ciò che serve = meno umido prodotto.",
    "Usa contenitori adeguati per evitare che il cibo si rovini.",
    "Se non puoi riutilizzarlo, conferiscilo correttamente nella raccolta organica: aiuta la produzione di biogas e compost industriale 🌍"
]

@bot.command()
async def gioeco(ctx, risposta: str = None):
    await ctx.send("♻️ Giochino sui rifiuti!")
    await ctx.send(
        "In che bidone va una banana?\n"
        "1️⃣ Plastica\n"
        "2️⃣ Umido\n\n"
        "👉 Scrivi: `$gioeco 1` oppure `$gioeco 2`"
    )

    
    if risposta == "1":
        await ctx.send("❌ Risposta sbagliata!")
    elif risposta == "2":
        await ctx.send("✅ Risposta giusta!")
    else:
        await ctx.send("⚠️ Usa solo 1 o 2")

@bot.command()
async def eco (txt, categoria):
    if categoria == "umido":
        await txt.send(random.choice(consigliumido))
    elif categoria == "plastica":
        await txt.send(random.choice(consigliplastica))
    elif categoria == "vetro":
        await txt.send(random.choice(consiglivetro))
    else:
        await txt.send("Categoria non valida. Usa: umido, plastica o vetro.")

bot.run()