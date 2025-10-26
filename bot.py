import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True  # permet de lire les messages
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot connecté en tant que {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

# récupère ton token depuis les variables d'environnement
TOKEN = os.getenv("TOKEN")