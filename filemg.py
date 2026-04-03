import discord
from discord.ext import commands
import os
import aiohttp
from discord.ui import Select, View

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

ROLE_MODERATOR = "Модератор"
ROLE_ADMIN = "Администратор"

def is_mod(member: discord.Member) -> bool:
    role_names = [r.name for r in member.roles]
    return ROLE_MODERATOR in role_names or ROLE_ADMIN in role_names

def mod_check():
    async def predicate(ctx):
        if is_mod(ctx.author):
            return True
        await ctx.send(":x: Нет прав", delete_after=5)
        return False
    return commands.check(predicate)

class FileMGSelect(Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Liberium 1.7", description="Нажми чтобы получить ссылку", emoji=":package:"),
            discord.SelectOption(label="Xworm Fixed", description="Нажми чтобы получить ссылку", emoji=":package:"),
        ]
        super().__init__(placeholder="Выберите инструмент...", options=options)

    async def callback(self, interaction: discord.Interaction):
        links = {
            "Liberium 2.1": "https://drive.google.com/file/d/1mEk7rnsES45tHWHJ0DB26M-NzjEp2Lxr/view?usp=drive_link",
            "Xworm 5.6 fixed": "https://drive.google.com/file/d/1hNIR82ihRQhs24fM4BgzbMY49ncZfrv3/view?usp=sharing",
        }
        selected = self.values[0]
        link = links[selected]
        embed = discord.Embed(
            title=f":inbox_tray: {selected}",
            description=f"[**Скачать {selected}**]({link})",
            color=discord.Color.purple()
        )
        embed.set_footer(text="FileMG | by sus1k")
        await interaction.response.send_message(embed=embed, ephemeral=True)

class FileMGView(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(FileMGSelect())

@bot.command(name="filemg")
@mod_check()
async def filemg(ctx, webhook_url: str = None):
    embed = discord.Embed(
        title="Выберите инструмент из категории",
        description="Выберите вариант в меню ниже, чтобы просмотреть подробную информацию и получить ссылку для скачивания.",
        color=discord.Color.purple()
    )
    embed.set_image(url="https://media.discordapp.net/attachments/1483812220499398717/1489559583658868736/standard.gif?ex=69d0dbf7&is=69cf8a77&hm=f92a855ef6b8de4b83e59d3df6382a9b4dff22065f9da0451e68b26e2e48dd7b&=")
    embed.set_footer(text="FileMG | by sus1k")
    if webhook_url:
        async with aiohttp.ClientSession() as session:
            webhook = discord.Webhook.from_url(webhook_url, session=session)
            await webhook.send(embed=embed, view=FileMGView())
        await ctx.message.delete()
    else:
        await ctx.send(embed=embed, view=FileMGView())

bot.run(os.getenv("TOKEN"))
