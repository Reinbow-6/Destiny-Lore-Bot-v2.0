"""
Destiny Lore Bot - Sistema modular para consultas de lore
Versión 2.0 - Arquitectura modular y escalable

Autor: Tu nombre
Descripción: Bot de Discord que actúa como cronista de la Torre,
            especializado en lore de Destiny con personalidad de The Speaker
"""

import discord
from discord.ext import commands
import asyncio
import os
from config import BotConfig
from modules.retrieval import LoreRetrieval
from commands.lore_commands import LoreCommands
from destiny_lore_bot_v2.utils.utility_commands import UtilityCommands

class DestinyLoreBot:
    """
    Clase principal del bot que maneja la inicialización y configuración
    """
    
    def __init__(self):
        """Inicializar el bot con configuración modular"""
        self.config = BotConfig()
        self.setup_bot()
        self.setup_modules()
        self.setup_commands()
    
    def setup_bot(self):
        """Configurar el bot de Discord con intents y prefijo"""
        intents = discord.Intents.default()
        intents.message_content = True
        
        self.bot = commands.Bot(
            command_prefix=self.config.COMMAND_PREFIX,
            intents=intents,
            description="Cronista de la Torre especializado en Lore de Destiny"
        )
        
        # Registrar eventos
        self.bot.event(self.on_ready)
        self.bot.event(self.on_command_error)
    
    def setup_modules(self):
        """Inicializar los módulos del sistema"""
        print("🔧 Inicializando módulos del sistema...")
        
        # Módulo de recuperación de datos
        self.retrieval = LoreRetrieval(self.config)
        
        # TODO: Futuras expansiones
        # self.dialogue = DialogueSystem(self.config)
        # self.bungie_client = BungieAPIClient(self.config)
        
        print(f"✅ Módulos inicializados correctamente")
    
    def setup_commands(self):
        """Registrar todos los comandos del bot"""
        print("📝 Registrando comandos...")
        
        # Registrar cogs (grupos de comandos)
        lore_commands = LoreCommands(self.bot, self.retrieval)
        utility_commands = UtilityCommands(self.bot, self.retrieval)
        
        # Agregar los cogs al bot
        asyncio.create_task(self.bot.add_cog(lore_commands))
        asyncio.create_task(self.bot.add_cog(utility_commands))
        
        print("✅ Comandos registrados correctamente")
    
    async def on_ready(self):
        """Evento cuando el bot se conecta exitosamente"""
        print(f"🌟 {self.bot.user} - Cronista de la Torre conectado!")
        print(f"📚 Servidor: {len(self.bot.guilds)} servidores")
        print(f"🔍 Sistema de recuperación: {self.retrieval.get_stats()}")
        print("=" * 50)
        
        # Opcional: Cambiar el estado del bot
        activity = discord.Activity(
            type=discord.ActivityType.watching,
            name="los secretos del universo | !info"
        )
        await self.bot.change_presence(activity=activity)
    
    async def on_command_error(self, ctx, error):
        """Manejo centralizado de errores"""
        if isinstance(error, commands.MissingRequiredArgument):
            embed = discord.Embed(
                title="📝 Parámetro Faltante",
                description=f"Uso correcto: `{ctx.prefix}{ctx.command} {ctx.command.signature}`",
                color=0xe74c3c
            )
            await ctx.send(embed=embed)
        
        elif isinstance(error, commands.CommandNotFound):
            # Silenciar errores de comandos no encontrados
            pass
        
        elif isinstance(error, commands.CommandOnCooldown):
            embed = discord.Embed(
                title="⏱️ Enfriamiento Activo",
                description=f"Debes esperar {error.retry_after:.1f} segundos antes de usar este comando nuevamente.",
                color=0xf39c12
            )
            await ctx.send(embed=embed)
        
        else:
            # Log de errores no manejados
            print(f"❌ Error no manejado en {ctx.command}: {error}")
            
            embed = discord.Embed(
                title="⚠️ Error del Cronista",
                description="He tenido dificultades accediendo a los archivos antiguos. Inténtalo nuevamente.",
                color=0xff6b6b
            )
            await ctx.send(embed=embed)
    
    def run(self):
        """Iniciar el bot"""
        print("🚀 Iniciando el Cronista de la Torre...")
        print("📖 Preparando archivos de lore...")
        
        if not self.config.DISCORD_TOKEN:
            print("❌ Error: DISCORD_TOKEN no configurado en variables de entorno")
            return
        
        try:
            self.bot.run(self.config.DISCORD_TOKEN)
        except discord.LoginFailure:
            print("❌ Error: Token de Discord inválido")
        except Exception as e:
            print(f"❌ Error crítico: {e}")

# Punto de entrada principal
if __name__ == "__main__":
    # Crear e iniciar el bot
    destiny_bot = DestinyLoreBot()
    destiny_bot.run()