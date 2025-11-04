import discord, requests, random
from discord.ext import commands

bot = commands.Bot("!", intents=discord.Intents.all())
# you need to remove this and put bot.run("bot token") at the bottom of this script 
bottokenlalalla = open(r"F:\seal-bot\token.txt").read().strip()
# ---------------------

# remove this or it wont work!!!
serveridddd = int(open(r"F:\seal-bot\server-id.txt").read().strip()) 
# ---------------------

@bot.event
async def on_guild_join(g): 
    if g.id != serveridddd: await g.leave()

@bot.command()
async def seal(ctx):
    if not ctx.guild or ctx.guild.id != serveridddd: return
    try:
        data = requests.get("https://api.github.com/repos/blowdryers/seal-image-bot/contents/seals").json()
        await ctx.send(random.choice([f["download_url"] for f in data if f["type"]=="file"]))
    except: pass

bot.run(bottokenlalalla)
