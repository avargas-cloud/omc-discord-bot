import os
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")  # opcional (para registrar rápido los comandos)
GUILD_ID = int(GUILD_ID) if GUILD_ID and GUILD_ID.isdigit() else None

intents = discord.Intents.default()
intents.guilds = True
intents.members = True  # necesario cuando manejemos roles

class MyBot(commands.Bot):
    async def setup_hook(self):
        # Sincroniza comandos de barra (slash). Más rápido si pones GUILD_ID
        if GUILD_ID:
            await self.tree.sync(guild=discord.Object(id=GUILD_ID))
        else:
            await self.tree.sync()

bot = MyBot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user} ({bot.user.id})")
    # Nombre de presencia opcional
    await bot.change_presence(activity=discord.Game(name="EA FC 26"))

@bot.tree.command(name="ping", description="Prueba que el bot está vivo")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("🏓 Pong! Estoy vivo y 24/7.", ephemeral=True)

if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError("No DISCORD_TOKEN env var set")
    bot.run(TOKEN)
