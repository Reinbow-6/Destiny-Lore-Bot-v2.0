"""
commands/utility_commands.py - Comandos utilitarios

Este módulo contiene comandos de apoyo y utilidad:
!info, !eventos, !stats, etc.
"""

import discord
from discord.ext import commands
import random

class UtilityCommands(commands.Cog):
    """
    Cog que maneja comandos utilitarios y de información
    """
    
    def __init__(self, bot, retrieval_system):
        """
        Inicializar el cog con el bot y el sistema de recuperación
        
        Args:
            bot: Instancia del bot de Discord
            retrieval_system: Sistema de recuperación de datos
        """
        self.bot = bot
        self.retrieval = retrieval_system
        self.config = retrieval_system.config
    
    @commands.command(name='info', aliases=['ayuda', 'help-lore'])
    async def info_command(self, ctx):
        """
        Mostrar información completa sobre el bot y sus capacidades
        
        Uso: !info
        """
        embed = discord.Embed(
            title="🎭 Cronista de la Torre",
            description="*Guardián de las historias que han forjado nuestro universo*\n\n"
                       "Soy una IA inspirada en **The Speaker**, dedicada a preservar y compartir "
                       "los conocimientos ancestrales del lore de Destiny.",
            color=self.config.EMBED_COLOR_PRIMARY
        )
        
        # Comandos disponibles
        available_types = self.retrieval.get_available_data_types()
        
        commands_text = ""
        if 'events' in available_types:
            commands_text += "`!lore-event [evento]` - Consultar eventos específicos\n"
        
        commands_text += "`!lore-npc [npc]` - Consultar NPCs *(próximamente)*\n"
        commands_text += "`!lore-book [libro]` - Consultar libros de lore *(próximamente)*\n"
        commands_text += "`!curiosidad` - Descubrir misterios aleatorios\n"
        commands_text += "`!eventos` - Ver lista de eventos disponibles\n"
        commands_text += "`!stats` - Estadísticas del sistema\n"
        
        embed.add_field(
            name="📜 Comandos del Cronista",
            value=commands_text,
            inline=False
        )
        
        # Ejemplos de uso
        examples_text = (
            "• `!lore-event Unveiling` - Historia del Unveiling\n"
            "• `!lore-event Collapse` - Información sobre el Colapso\n"
            "• `!curiosidad` - Misterio cósmico aleatorio\n"
            "• `!eventos` - Ver eventos en la base de datos"
        )
        
        embed.add_field(
            name="🌟 Ejemplos de Consultas",
            value=examples_text,
            inline=False
        )
        
        # Características del sistema
        features_text = (
            "✅ Búsqueda inteligente por relevancia\n"
            "✅ Personalidad de cronista histórico\n"
            "✅ Respuestas contextualizadas\n"
            "✅ Sistema modular y escalable"
        )
        
        embed.add_field(
            name="🔮 Características",
            value=features_text,
            inline=True
        )
        
        # Estado del sistema
        stats = self.retrieval.get_stats()
        embed.add_field(
            name="📊 Base de Conocimientos",
            value=stats,
            inline=True
        )
        
        # Footer
        embed.set_footer(
            text=f"Cronista v{self.config.BOT_VERSION} • Inspirado en The Speaker",
            icon_url="https://cdn.iconscout.com/icon/free/png-256/destiny-2-569336.png"
        )
        
        # Añadir cita inspiradora de The Speaker
        speaker_quotes = [
            "*\"Los viajeros nos dejaron algo más que tecnología... nos dieron esperanza.\"*",
            "*\"En la oscuridad, la Luz encuentra su camino.\"*",
            "*\"Los secretos del universo están escritos en las estrellas.\"*",
            "*\"Cada guardián lleva en sí la historia de la humanidad.\"*",
            "*\"El destino no está escrito en piedra, sino forjado con voluntad.\"*"
        ]
        
        embed.add_field(
            name="💫 Sabiduría Ancestral",
            value=random.choice(speaker_quotes),
            inline=False
        )
        
        await ctx.send(embed=embed)
    
    @commands.command(name='eventos', aliases=['events', 'lista', 'timeline'])
    async def eventos_command(self, ctx, limite: int = 10):
        """
        Mostrar lista de eventos disponibles en la base de datos
        
        Uso: !eventos [límite]
        Ejemplo: !eventos 15
        """
        if limite > 25:
            limite = 25
        elif limite < 5:
            limite = 5
        
        if not self.retrieval.data['events']:
            embed = discord.Embed(
                title="📚 Sin Eventos",
                description="No hay eventos cargados en el sistema actualmente.",
                color=self.config.EMBED_COLOR_ERROR
            )
            await ctx.send(embed=embed)
            return
        
        # Obtener muestra aleatoria de eventos
        events_sample = random.sample(
            self.retrieval.data['events'], 
            min(limite, len(self.retrieval.data['events']))
        )
        
        # Crear lista formateada
        events_list = ""
        for i, event in enumerate(events_sample, 1):
            title = event.get('title', 'Evento Sin Título')
            tags = event.get('tags', [])
            tags_text = f" `{tags[0]}`" if tags else ""
            events_list += f"**{i}.** {title}{tags_text}\n"
        
        embed = discord.Embed(
            title="🕐 Cronología de Eventos",
            description=f"*Una muestra de {len(events_sample)} eventos de nuestros archivos:*\n\n{events_list}",
            color=self.config.EMBED_COLOR_SUCCESS
        )
        
        # Instrucciones de uso
        embed.add_field(
            name="💡 Cómo Consultar",
            value="Usa `!lore-event [nombre del evento]` para obtener información detallada sobre cualquier evento.",
            inline=False
        )
        
        # Footer con estadísticas
        total_events = len(self.retrieval.data['events'])
        embed.set_footer(text=f"Mostrando {len(events_sample)} de {total_events} eventos totales")
        
        await ctx.send(embed=embed)
    
    @commands.command(name='stats', aliases=['estadisticas', 'status'])
    async def stats_command(self, ctx):
        """
        Mostrar estadísticas detalladas del sistema
        
        Uso: !stats
        """
        embed = discord.Embed(
            title="📊 Estadísticas del Cronista",
            description="*Estado actual del sistema de archivos ancestrales*",
            color=self.config.EMBED_COLOR_PRIMARY
        )
        
        # Estadísticas de datos
        events_count = len(self.retrieval.data['events'])
        npcs_count = len(self.retrieval.data['npcs'])
        books_count = len(self.retrieval.data['books'])
        
        data_stats = (
            f"📜 **Eventos:** {events_count}\n"
            f"👥 **NPCs:** {npcs_count}\n"
            f"📚 **Libros:** {books_count}\n"
            f"🔄 **Total Entradas:** {events_count + npcs_count + books_count}"
        )
        
        embed.add_field(
            name="📈 Base de Datos",
            value=data_stats,
            inline=True
        )
        
        # Estado de funcionalidades
        available_types = self.retrieval.get_available_data_types()
        
        functionality_status = ""
        functionality_status += f"{'✅' if 'events' in available_types else '❌'} Consulta de Eventos\n"
        functionality_status += f"{'✅' if 'npcs' in available_types else '⚠️'} Consulta de NPCs\n"
        functionality_status += f"{'✅' if 'books' in available_types else '⚠️'} Consulta de Libros\n"
        functionality_status += "✅ Sistema de Curiosidades\n"
        
        embed.add_field(
            name="⚙️ Funcionalidades",
            value=functionality_status,
            inline=True
        )
        
        # Información del servidor
        server_info = (
            f"🏰 **Servidores:** {len(self.bot.guilds)}\n"
            f"👥 **Usuarios:** {len(set(self.bot.get_all_members()))}\n"
            f"⚡ **Latencia:** {round(self.bot.latency * 1000)}ms\n"
            f"🔧 **Versión:** {self.config.BOT_VERSION}"
        )
        
        embed.add_field(
            name="🌐 Sistema",
            value=server_info,
            inline=False
        )
        
        # Próximas funcionalidades
        upcoming_features = (
            "🔮 Comando `!dialogar` con IA conversacional\n"
            "🔍 Búsqueda semántica avanzada\n"
            "🌐 Integración con API de Bungie\n"
            "💾 Persistencia de sesiones de usuario"
        )
        
        embed.add_field(
            name="🚀 Próximamente",
            value=upcoming_features,
            inline=False
        )
        
        embed.set_footer(text="El cronista evoluciona constantemente para servir mejor a los Guardianes")
        
        await ctx.send(embed=embed)
    
    @commands.command(name='version', aliases=['ver', 'v'])
    async def version_command(self, ctx):
        """
        Mostrar información de versión del bot
        
        Uso: !version
        """
        embed = discord.Embed(
            title=f"🔧 Cronista de la Torre v{self.config.BOT_VERSION}",
            description="*Información técnica del sistema*",
            color=self.config.EMBED_COLOR_PRIMARY
        )
        
        # Información de versión
        version_info = (
            f"**Bot Version:** {self.config.BOT_VERSION}\n"
            f"**Architecture:** Modular Design\n"
            f"**Discord.py:** {discord.__version__}\n"
            f"**Python:** 3.8+"
        )
        
        embed.add_field(
            name="🏗️ Información Técnica",
            value=version_info,
            inline=True
        )
        
        # Características de esta versión
        current_features = (
            "• Sistema modular de comandos\n"
            "• Búsqueda inteligente por relevancia\n"
            "• Personalidad de cronista histórico\n"
            "• Soporte para múltiples tipos de datos\n"
            "• Gestión centralizada de configuración"
        )
        
        embed.add_field(
            name="✨ Esta Versión Incluye",
            value=current_features,
            inline=False
        )
        
        embed.set_footer(text="Desarrollado con pasión por el lore de Destiny")
        
        await ctx.send(embed=embed)