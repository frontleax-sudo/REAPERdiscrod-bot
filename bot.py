import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="/", intents=intents)


@bot.event
async def on_ready():
    synced = await bot.tree.sync()
    print(f"Синхронизировано {len(synced)} команд")



@bot.event
async def on_message(message):

    if message.author.bot:
        return

    if isinstance(message.channel, discord.DMChannel):

        channel = bot.get_channel(1480020001766379712)

        await channel.send(
            f"📩 Сообщение от {message.author}:\n{message.content}"
        )

    await bot.process_commands(message)

@bot.tree.command(name="hello", description="hello command", guild=discord.Object(id=GUILD_ID))
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message("Hello!")

@bot.tree.command(name="clear", description="Удалить сообщения" , guild=discord.Object(id=GUILD_ID))
async def clear(interaction: discord.Interaction, amount: int):

    await interaction.response.defer(ephemeral=True)

    channel = interaction.channel

    deleted = await channel.purge(limit=amount)

    await interaction.followup.send(
        f"Удалено {len(deleted)} сообщений",
        ephemeral=True
    )

@bot.tree.command(name="dm", description="Отправить сообщение пользователю", guild=discord.Object(id=GUILD_ID))
async def dm(interaction: discord.Interaction, user: discord.Member, message: str, amount: int):

    await interaction.response.defer(ephemeral=True)

    try:
        for i in range(amount):
            await user.send(message)

        await interaction.followup.send(
            f"Отправлено {amount} сообщений пользователю {user.mention}"
        )

    except Exception:
        await interaction.followup.send(
            "Не удалось отправить сообщение (возможно закрыты ЛС)"
        )


bot.run(TOKEN)



