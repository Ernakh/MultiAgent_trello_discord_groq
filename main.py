import os
import asyncio

import discord
from dotenv import load_dotenv

from agents.team import project_team

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot conectado como {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if client.user not in message.mentions:
        return

    prompt = (
        message.content
        .replace(f"<@{client.user.id}>", "")
        .strip()
    )

    # Feedback inicial
    await message.channel.send(
        "👨‍💼 **PM:** Solicitação recebida. Criando a tarefa no Trello..."
    )

    # Mantém o event loop do Discord livre enquanto
    # o workflow multi-agent é executado.
    async with message.channel.typing():
        response = await asyncio.to_thread(
                project_team.run,
                prompt
            )
    # Feedback do workflow
    await message.channel.send(
        "📋 **PM:** Tarefa criada e encaminhada para execução."
    )

    await message.channel.send(
        "👨‍💻 **Executor:** Tarefa recebida. Execução realizada e resultado registrado no Trello."
    )

    # Resposta final do Team
    await message.channel.send(
        "✅ **Executor:** Atividade concluída. Card movido para **DONE**."
    )

    # Resposta final do Team
    text = response.content

    if text:
        for i in range(0, len(text), 2000):
            await message.channel.send(
                text[i:i + 2000]
            )

client.run(DISCORD_TOKEN)