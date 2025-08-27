"""
Destiny Lore Bot - Sistema modular para consultas de lore
Versión 2.0 - Arquitectura modular y escalable

Autor: Reinbow-6
Descripción: Bot de Discord que actúa como cronista de la Torre,
            especializado en lore de Destiny con personalidad de The Speaker
"""

import os
import asyncio
import discord
from discord.ext import commands

from config import BotConfig
from commands.lore_commands import LoreCommands
from utils.utility_commands import UtilityCommands
from modules.retrieval import LoreRetrieval

class DestinyLoreBot:
    """
    Clase principal del bot que maneja la inicialización y configuración
    """
    
    def __init__(self):
        """Inicializar el bot con configuración modular"""
        self.config = BotConfig()
        self.retrieval = LoreRetrieval(self.config)
        self.bot = self.setup_bot()
    
    def setup_bot(self):
        """Configurar el bot de Discord con intents y prefijo"""
        intents = discord.Intents.default()
        intents.message_content = True
        
        bot = commands.Bot(
            command_prefix=self.config.COMMAND_PREFIX,
            intents=intents,
            description="Cronista de la Torre especializado en Lore de Destiny"
        )
        
        # Registrar eventos usando decoradores
        @bot.event
        async def on_ready():
            print(f"🌟 {bot.user} - Cronista de la Torre conectado!")
            print(f"📚 Servidor: {len(bot.guilds)} servidores")
            print(f"🔍 Sistema de recuperación: {self.retrieval.get_stats()}")
            print("=" * 50)
            activity = discord.Activity(
                type=discord.ActivityType.watching,
                name="los secretos del universo | !info"
            )
            await bot.change_presence(activity=activity)
        
        @bot.event
        async def on_command_error(ctx, error):
            if isinstance(error, commands.MissingRequiredArgument):
                embed = discord.Embed(
                    title="📝 Parámetro Faltante",
                    description=f"Uso correcto: `{ctx.prefix}{ctx.command} {ctx.command.signature}`",
                    color=0xe74c3c
                )
                await ctx.send(embed=embed)
            elif isinstance(error, commands.CommandNotFound):
                pass
            elif isinstance(error, commands.CommandOnCooldown):
                embed = discord.Embed(
                    title="⏱️ Enfriamiento Activo",
                    description=f"Debes esperar {error.retry_after:.1f} segundos antes de usar este comando nuevamente.",
                    color=0xf39c12
                )
                await ctx.send(embed=embed)
            else:
                print(f"❌ Error no manejado en {ctx.command}: {error}")
                embed = discord.Embed(
                    title="⚠️ Error del Cronista",
                    description="He tenido dificultades accediendo a los archivos antiguos. Inténtalo nuevamente.",
                    color=0xff6b6b
                )
                await ctx.send(embed=embed)
        
        return bot

    async def setup_commands(self):
        """Registrar todos los comandos del bot"""
        print("📝 Registrando comandos...")
        await self.bot.add_cog(LoreCommands(self.bot, self.retrieval))
        await self.bot.add_cog(UtilityCommands(self.bot, self.retrieval))
        print("✅ Comandos registrados correctamente")
    
    def run(self):
        """Iniciar el bot"""
        print("🚀 Iniciando el Cronista de la Torre...")
        print("📖 Preparando archivos de lore...")
        
        if not self.config.DISCORD_TOKEN:
            print("❌ Error: DISCORD_TOKEN no configurado en variables de entorno")
            return
        
        async def start_bot():
            await self.setup_commands()
            await self.bot.start(self.config.DISCORD_TOKEN)
        
        try:
            asyncio.run(start_bot())
        except discord.LoginFailure:
            print("❌ Error: Token de Discord inválido")
        except Exception as e:
            print(f"❌ Error crítico: {e}")

# Punto de entrada principal
if __name__ == "__main__":
    # Crear e iniciar el bot
    destiny_bot = DestinyLoreBot()
    destiny_bot.run()