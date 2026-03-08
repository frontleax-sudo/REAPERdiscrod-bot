import discord
from discord.ext import commands
import os


intents = discord.Intents.all()
bot = commands.Bot(command_prefix='/', intents=intents)
bot.run(os.getenv("TOKEN"))

GUILD_ID = 1462226236884386030  

@bot.event
async def on_ready():
    guild = discord.Object(id=GUILD_ID)
    bot.tree.clear_commands(guild=None)  # очищает глобальные
    await bot.tree.sync(guild=guild)
    print("Команды синхронизированы")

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

@bot.tree.command(name="clear", description="Удалить сообщения", guild=discord.Object(id=GUILD_ID))
async def clear(interaction: discord.Interaction, amount: int):

    if not interaction.user.guild_permissions.manage_messages:
        await interaction.response.send_message("У вас нет прав на использование этой команды", ephemeral=True)
        return

    await interaction.response.defer()
    deleted = await interaction.channel.purge(limit=amount)
    await interaction.followup.send(f"Удалено {len(deleted)} сообщений", ephemeral=True)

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






