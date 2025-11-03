import discord, requests, random
from discord.ext import commands

bot = commands.Bot(command_prefix="!", intents=discord.Intents.default())
bot.intents.message_content = True

@bot.command()
async def seal(ctx):
    try:
        files = [f["download_url"] for f in requests.get("https://api.github.com/repos/blowdryers/seal-image-bot/contents/seals").json() if f["type"]=="file"]
        await ctx.send(random.choice(files) if files else "Nothing found? GitHub might be down.")
    except: await ctx.send("Nothing found? Github might be down.")

bot.run("put your bot token here!!")
