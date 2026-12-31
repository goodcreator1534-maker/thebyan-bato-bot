import discord
import random
import os
import asyncio
from discord.ext import commands
from discord import app_commands
from flask import Flask
from threading import Thread

# ===== Renderでスリープしないよう対策 =====
app = Flask('')

@app.route('/')
def home():
    return "ザ𰻞ばとーbot起動中"

def run():
    # Renderが指定するポート番号を自動で取得する
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.start()

# ===== Discord Bot =====
TOKEN = os.environ["TOKEN"]

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

AIUEO = ["汚いジャイアン", "ザビャンの生え際は頭頂部", "【悲報】ザビャン、地球に住んでいる", "#ヒカマーズルネサンス", "🤓←ザビャン", "迷路みたいで話が見えないよザビャンきゅん", "ザビャカスファン共、口論したいなら知識をつけてこい🤪", "反ザビャン万歳🙌", "ザビャンの脳みそ、カプチーノにされちゃったの？🥺", "aiが可哀想", "薄い本(hikakin_mania)", "ボカロP(笑)", "インフルエンサー(笑)", "電力と水がかわいそう", "イタリアに土下座しろ", "おもんねーよ4ね", "ザビャン・アナル丸"]

stop_flag = False
_synced = False

# ===== 共通の連続送信処理（エラー表示機能付き） =====
async def send_loop(interaction: discord.Interaction, 回数: int, is_random: bool):
    global stop_flag
    回数 = max(1, min(回数, 50))
    stop_flag = False
    
    await interaction.response.defer()
    
    channel = interaction.channel
    if channel is None:
        await interaction.followup.send("チャンネルが取得できないため実行できません")
        return

    try:
        for i in range(回数):
            if stop_flag:
                await channel.send("止めたで")
                stop_flag = False
                return
            
            text = random.choice(AIUEO) if is_random else ("設x設x設x設x 愛液愛液愛液愛液　えっちえっちえっちえっち　抜ける👍抜ける👍抜ける👍抜ける👍　射精射精射精射精　ごしごしごしごし　膣膣膣膣　お尻お尻お尻お尻　変態変態変態変態　満己満己満己満己　TN己TN己TN己TN己　クンニクンニクンニクンニ　オナニーオナニーオナニーオナニー　アナ、ゥアナ、ゥアナ、ゥアナ、ゥ　金玉金玉金玉金玉　イラマチオ イラマチオ イラマチオ イラマチオ　スカトロ スカトロ スカトロ スカトロ　マスカキ マスカキ マスカキ マスカキ　中出し中出し中出し中出し　淫乱淫乱淫乱淫乱　クリトリス クリトリス クリトリス　潮吹き 潮吹き 潮吹き 潮吹き　ロリコン ロリコン ロリコン ロリコン　手コキ手コキ手コキ手コキ　満己満己満己満己　イクイクイクイク　エロエロエロエロ　マラマラマラマラ　TENGA TENGA TENGA TENGA TN TN TN TN カキカキカキカキ　アナニーアナニーアナニーアナニー　卑猥卑猥卑猥卑猥　強姦強姦強姦強姦　青姦青姦青姦青姦　痴漢痴漢痴漢痴漢　和姦和姦和姦和姦　近親相姦 近親相姦 近親相姦　ふたなり ふたなり ふたなり ふたなり　下ネタ下ネタ下ネタ下ネタ　陰毛陰毛陰毛陰毛　孕ませ孕ませ孕ませ孕ませ　亀頭亀頭亀頭　股股股股　早漏早漏早漏")
            await channel.send(text)
            
            if i < 回数 - 1:
                await asyncio.sleep(1.0)
        
        stop_flag = False
        await interaction.followup.send("おわり")

    except discord.Forbidden:
        # 権限不足のときに「考え中」で止まらず教えてくれる
        await interaction.followup.send("エラー：このチャンネルにメッセージを送る権限がありません！")
    except Exception as e:
        # その他のエラーもDiscord上に表示する
        await interaction.followup.send(f"エラーが発生しました: {e}")

# ===== スラッシュコマンド定義 =====
@bot.tree.command(name="ばとー", description="ランダムにばとーテキストを送信する")
async def bato(interaction: discord.Interaction):
    reply = random.choice(AIUEO)
    await interaction.response.send_message(reply)

@bot.tree.command(name="いけ", description="行ってきます")
@app_commands.describe(回数="何回送るか")
async def ike(interaction: discord.Interaction, 回数: int = 1):
    await send_loop(interaction, 回数, is_random=True)

@bot.tree.command(name="さえんす", description="なんだ亀頭か")
@app_commands.describe(回数="何回送るか")
async def saensu(interaction: discord.Interaction, 回数: int = 1):
    await send_loop(interaction, 回数, is_random=False)

@bot.tree.command(name="すとっぷ", description="スパムを止める")
async def stop(interaction: discord.Interaction):
    global stop_flag
    stop_flag = True
    await interaction.response.send_message("止めるで")

# ===== イベント =====
@bot.event
async def on_ready():
    global _synced
    print(f"ログイン: {bot.user}", flush=True)
    
    if not _synced:
        try:
            synced = await bot.tree.sync()
            print(f"グローバルコマンド同期完了: {len(synced)}個", flush=True)
            _synced = True
        except Exception as e:
            print(f"同期エラー: {e}", flush=True)

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if bot.user not in message.mentions:
        return
    reply = random.choice(AIUEO)
    await message.channel.send(reply)

# ===== 起動 =====
keep_alive()
bot.run(TOKEN)
