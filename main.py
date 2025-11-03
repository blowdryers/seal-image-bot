import discord
import requests
import random
from discord.ext import commands

xd = commands.Bot(command_prefix="!", intents=discord.Intents.default())

@xd.event
async def on_ready():
    print(f"Discord bot connected as user: {xd.user}!")

@xd.command()
async def seal(ctx):
    urls = [
        "https://meme-api.com/gimme/seals",
        "https://meme-api.com/gimme/SeaPuppy"
    ]
    api = random.choice(urls)
    try:
        r = requests.get(api, timeout=10)
        if r.status_code == 200:
            data = r.json()
            if "url" in data:
                await ctx.send(data["url"])
            else:
                await ctx.send("https://upload.wikimedia.org/wikipedia/commons/6/6f/Harbor_Seal_Phoca_vitulina.jpg")
        else:
            await ctx.send("https://upload.wikimedia.org/wikipedia/commons/6/6f/Harbor_Seal_Phoca_vitulina.jpg")
    except:
        await ctx.send("https://upload.wikimedia.org/wikipedia/commons/6/6f/Harbor_Seal_Phoca_vitulina.jpg")

xd.run("enter your token here!!")
