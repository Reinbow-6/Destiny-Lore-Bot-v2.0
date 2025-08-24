"""
commands/lore_commands.py - Comandos principales de lore

Este módulo contiene todos los comandos relacionados con consultas de lore:
!lore-event, !lore-npc, !lore-book, !curiosidad
"""

import discord
from discord.ext import commands
from typing import Optional
import random

class LoreCommands(commands.Cog):
    """
    Cog que maneja todos los comandos de consulta de lore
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
    
    @commands.command(name='lore-event', aliases=['evento', 'event'])
    @commands.cooldown(1, 3, commands.BucketType.user)
    async def lore_event_command(self, ctx, *, evento_nombre: str = None):
        """
        Buscar información sobre un evento específico del lore
        
        Uso: !lore-event [nombre del evento]
        Ejemplo: !lore-event Unveiling
        """
        if not evento_nombre:
            embed = discord.Embed(
                title="📜 Consulta de Evento",
                description="Especifica el nombre del evento que deseas consultar.\n\n"
                           "**Uso:** `!lore-event [nombre del evento]`\n"
                           "**Ejemplo:** `!lore-event Unveiling`",
                color=self.config.EMBED_COLOR_WARNING
            )
            await ctx.send(embed=embed)
            return
        
        async with ctx.typing():
            try:
                # Buscar eventos relevantes
                matches = self.retrieval.search_events(evento_nombre, limit=3)
                
                if not matches:
                    # No se encontraron resultados
                    embed = discord.Embed(
                        title="🔍 Búsqueda Sin Resultados",
                        description=f"No he encontrado registros sobre **'{evento_nombre}'** en mis archivos.\n\n"
                                   f"*Quizás podrías intentar con términos más generales o verificar la escritura.*",
                        color=self.config.EMBED_COLOR_ERROR
                    )
                    embed.set_footer(text="💡 Usa !eventos para ver una lista de eventos disponibles")
                    await ctx.send(embed=embed)
                    return
                
                # Tomar el mejor resultado
                best_match = matches[0]
                event_data = best_match['data']
                
                # Crear embed con la información del evento
                embed = self._create_event_embed(event_data, best_match['score'])
                
                # Si hay múltiples resultados, mencionarlos
                if len(matches) > 1:
                    other_matches = [match['data']['title'] for match in matches[1:]]
                    embed.add_field(
                        name="📚 Eventos Relacionados",
                        value=", ".join(other_matches),
                        inline=False
                    )
                
                await ctx.send(embed=embed)
                
            except Exception as e:
                await self._send_error_embed(ctx, f"Error procesando consulta: {str(e)}")
    
    @commands.command(name='lore-npc', aliases=['npc', 'personaje'])
    @commands.cooldown(1, 3, commands.BucketType.user)
    async def lore_npc_command(self, ctx, *, npc_nombre: str = None):
        """
        Buscar información sobre un NPC específico (funcionalidad futura)
        
        Uso: !lore-npc [nombre del NPC]
        Ejemplo: !lore-npc The Speaker
        """
        embed = discord.Embed(
            title="🚧 Funcionalidad en Desarrollo",
            description="La consulta de NPCs estará disponible próximamente.\n\n"
                       "**Estado actual:** Esperando archivo `npcs.jsonl`\n"
                       "**Uso futuro:** `!lore-npc [nombre del NPC]`",
            color=self.config.EMBED_COLOR_WARNING
        )
        embed.set_footer(text="Mientras tanto, puedes usar !lore-event para consultar eventos")
        await ctx.send(embed=embed)
    
    @commands.command(name='lore-book', aliases=['libro', 'book'])
    @commands.cooldown(1, 3, commands.BucketType.user)
    async def lore_book_command(self, ctx, *, libro_nombre: str = None):
        """
        Buscar información sobre un libro de lore específico (funcionalidad futura)
        
        Uso: !lore-book [nombre del libro]
        Ejemplo: !lore-book Book of Sorrows
        """
        embed = discord.Embed(
            title="🚧 Funcionalidad en Desarrollo",
            description="La consulta de libros de lore estará disponible próximamente.\n\n"
                       "**Estado actual:** Esperando archivo `books.jsonl`\n"
                       "**Uso futuro:** `!lore-book [nombre del libro]`",
            color=self.config.EMBED_COLOR_WARNING
        )
        embed.set_footer(text="Mientras tanto, puedes usar !lore-event para consultar eventos")
        await ctx.send(embed=embed)
    
    @commands.command(name='curiosidad', aliases=['curiosity', 'misterio', 'random'])
    @commands.cooldown(1, 5, commands.BucketType.user)
    async def curiosidad_command(self, ctx):
        """
        Obtener una curiosidad aleatoria del lore de Destiny
        
        Uso: !curiosidad
        """
        async with ctx.typing():
            try:
                # Obtener un evento aleatorio
                random_event = self.retrieval.get_random_event()
                
                if not random_event:
                    embed = discord.Embed(
                        title="⚠️ Sin Datos",
                        description="No tengo eventos disponibles para mostrar curiosidades.",
                        color=self.config.EMBED_COLOR_ERROR
                    )
                    await ctx.send(embed=embed)
                    return
                
                # Crear embed de curiosidad
                embed = self._create_curiosity_embed(random_event)
                await ctx.send(embed=embed)
                
            except Exception as e:
                await self._send_error_embed(ctx, f"Error generando curiosidad: {str(e)}")
    
    def _create_event_embed(self, event_data: dict, relevance_score: float) -> discord.Embed:
        """
        Crear un embed elegante para mostrar información de un evento
        
        Args:
            event_data: Datos del evento
            relevance_score: Puntaje de relevancia de la búsqueda
            
        Returns:
            discord.Embed: Embed formateado
        """
        title = event_data.get('title', 'Evento Desconocido')
        short_desc = event_data.get('short', '')
        full_desc = event_data.get('description', '')
        
        # Usar descripción corta si existe, sino la completa (truncada)
        description_text = short_desc if short_desc else full_desc[:200] + "..." if len(full_desc) > 200 else full_desc
        
        embed = discord.Embed(
            title=f"📜 {title}",
            description=description_text,
            color=self.config.EMBED_COLOR_PRIMARY
        )
        
        # Añadir campos adicionales si existen
        if event_data.get('tags'):
            tags_text = ", ".join([f"`{tag}`" for tag in event_data['tags'][:5]])  # Máximo 5 tags
            embed.add_field(name="🏷️ Categorías", value=tags_text, inline=True)
        
        if event_data.get('source'):
            embed.add_field(name="📖 Fuente", value=event_data['source'], inline=True)
        
        # Si hay descripción completa y es diferente de la mostrada, ofrecer más info
        if full_desc and short_desc and len(full_desc) > len(short_desc):
            embed.add_field(
                name="📋 Información Completa",
                value="*Usa la reacción 📖 para ver la descripción completa*",
                inline=False
            )
        
        # Footer con información del cronista
        embed.set_footer(
            text=f"Cronista de la Torre • Relevancia: {relevance_score:.1f}",
            icon_url="https://cdn.iconscout.com/icon/free/png-256/destiny-2-569336.png"
        )
        
        return embed
    
    def _create_curiosity_embed(self, event_data: dict) -> discord.Embed:
        """
        Crear un embed especial para curiosidades aleatorias
        
        Args:
            event_data: Datos del evento aleatorio
            
        Returns:
            discord.Embed: Embed de curiosidad formateado
        """
        title = event_data.get('title', 'Misterio Cósmico')
        short_desc = event_data.get('short', event_data.get('description', ''))
        
        # Intros misteriosos para curiosidades
        curiosity_intros = [
            "🔍 **Curiosidad Cósmica**",
            "📜 **Misterios del Universo**",
            "⭐ **Secretos de la Torre**",
            "🌌 **Sabiduría Ancestral**",
            "🔮 **Crónicas Perdidas**",
            "💫 **Enigmas del Destino**",
            "🌠 **Revelaciones Antiguas**"
        ]
        
        embed = discord.Embed(
            title=random.choice(curiosity_intros),
            description=f"**{title}**\n\n{short_desc[:300]}{'...' if len(short_desc) > 300 else ''}",
            color=0xffd700  # Color dorado para curiosidades
        )
        
        # Añadir comentarios de historiador
        historian_comments = [
            "*Los secretos del universo se revelan a quienes buscan...*",
            "*Tal es la complejidad de los eventos cósmicos...*",
            "*Los misterios antiguos siguen resonando en el presente...*",
            "*Cada fragmento de historia ilumina nuestro destino...*",
            "*En los archivos de la Torre se preservan estas verdades...*"
        ]
        
        embed.add_field(
            name="💭 Reflexión del Cronista",
            value=random.choice(historian_comments),
            inline=False
        )
        
        if event_data.get('tags'):
            embed.add_field(
                name="🏷️ Temas Relacionados",
                value=", ".join([f"`{tag}`" for tag in event_data['tags'][:3]]),
                inline=True
            )
        
        embed.set_footer(text="✨ Usa !curiosidad para descubrir más misterios cósmicos")
        
        return embed
    
    async def _send_error_embed(self, ctx, error_message: str):
        """
        Enviar embed de error con estilo del cronista
        
        Args:
            ctx: Contexto del comando
            error_message: Mensaje de error a mostrar
        """
        embed = discord.Embed(
            title="⚠️ Dificultades en los Archivos",
            description=f"*El cronista ha experimentado dificultades accediendo a los registros ancestrales.*\n\n"
                       f"**Detalles técnicos:** {error_message}\n\n"
                       f"*Por favor, inténtalo nuevamente en unos momentos.*",
            color=self.config.EMBED_COLOR_ERROR
        )
        embed.set_footer(text="Si el problema persiste, contacta a los administradores de la Torre")
        await ctx.send(embed=embed)

    # Eventos para reacciones (funcionalidad futura)
    @commands.Cog.listener()
    async def on_reaction_add(self, reaction, user):
        """
        Manejar reacciones para expandir información (funcionalidad futura)
        
        TODO: Implementar sistema de reacciones para:
        - 📖: Mostrar descripción completa
        - 🔍: Mostrar eventos relacionados
        - ⭐: Marcar como favorito
        """
        # TODO: Implementar cuando se necesite expandir funcionalidad
        pass