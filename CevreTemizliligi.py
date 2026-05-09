import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def geri_donusum(ctx):
    await ctx.send(f'Cam, kagit, karton, plastik, metal, tekstil, elektronik atiklar, piller ve bitkisel yaglar geri donusturulebilir atik çeşitleridir.')

@bot.command()
async def plastik(ctx):
    await ctx.send(f'Plastigin ayrismasinin yaklasik 1,000 yil surdugun biliyor muydunuz?')

@bot.command()
async def cam(ctx):
    await ctx.send(f'Cam ayrismasinin yaklasik 1,000,000 yil surdugun biliyor muydunuz?')

@bot.command()
async def hizli(ctx):
    await ctx.send(f'Bazi organik gida atiklarinin yaklasik bir hafta icinde ayristigini biliyor muydunuz?')

@bot.command()
async def durdurmak(ctx):
    await ctx.send(f'Tek kullanimlik plastikler (poset, sise, catal-bicak) yerine yeniden kullanilabilir urunler tercih edin.')

bot.run("")

#put your discord token in line 36
