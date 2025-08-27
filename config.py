"""
config.py - Configuración centralizada del bot

Este archivo maneja todas las variables de configuración,
rutas de archivos y configuraciones del sistema.
"""

import os
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

class BotConfig:
    """
    Clase de configuración centralizada para el bot
    Maneja variables de entorno, rutas y configuraciones generales
    """
    
    def __init__(self):
        """Inicializar configuración cargando variables de entorno"""
        self.load_environment_variables()
        self.setup_paths()
        self.setup_bot_settings()
    
    def load_environment_variables(self):
        """Cargar variables de entorno necesarias"""
        self.DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
        self.HUGGINGFACE_API_KEY = os.getenv('HUGGINGFACE_API_KEY')  # Para futuro uso
        self.BUNGIE_API_KEY = os.getenv('BUNGIE_API_KEY')  # Para futuro uso
        
        # Validar variables críticas
        if not self.DISCORD_TOKEN:
            print("⚠️  DISCORD_TOKEN no encontrado en variables de entorno")
    
    def setup_paths(self):
        """Configurar rutas de archivos y directorios"""
        self.BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.DATA_DIR = os.path.join(self.BASE_DIR, 'data')
        
        # Rutas de archivos de datos
        self.EVENTS_FILE = os.path.join(self.DATA_DIR, 'events.jsonl')
        self.NPCS_FILE = os.path.join(self.DATA_DIR, 'npcs.jsonl')
        self.BOOKS_FILE = os.path.join(self.DATA_DIR, 'books.jsonl')
    
    def setup_bot_settings(self):
        """Configurar ajustes generales del bot"""
        self.COMMAND_PREFIX = '!'
        self.BOT_VERSION = "2.0"
        self.BOT_DESCRIPTION = "Cronista de la Torre - Especialista en Lore de Destiny"
        
        # Configuraciones de funcionalidad
        self.MAX_SEARCH_RESULTS = 5
        self.COMMAND_COOLDOWN = 3  # segundos
        self.EMBED_COLOR_PRIMARY = 0x4a90e2
        self.EMBED_COLOR_SUCCESS = 0x2ecc71
        self.EMBED_COLOR_ERROR = 0xe74c3c
        self.EMBED_COLOR_WARNING = 0xf39c12
        
        # Configuraciones de personalidad del bot
        self.SPEAKER_PERSONALITY = {
            'tone': 'solemne_y_sabio',
            'style': 'cronista_historico',
            'inspiration': 'The_Speaker',
            'language_preference': 'spanish'
        }
    
    def get_embed_colors(self) -> Dict[str, int]:
        """Devolver diccionario de colores para embeds"""
        return {
            'primary': self.EMBED_COLOR_PRIMARY,
            'success': self.EMBED_COLOR_SUCCESS,
            'error': self.EMBED_COLOR_ERROR,
            'warning': self.EMBED_COLOR_WARNING
        }
    
    def get_data_file_paths(self) -> Dict[str, str]:
        """Devolver diccionario con rutas de archivos de datos"""
        return {
            'events': self.EVENTS_FILE,
            'npcs': self.NPCS_FILE,
            'books': self.BOOKS_FILE
        }
    
    def validate_setup(self) -> bool:
        """Validar que la configuración esté completa"""
        required_files = [self.EVENTS_FILE]  # Por ahora solo events es requerido
        
        for file_path in required_files:
            if not os.path.exists(file_path):
                print(f"❌ Archivo requerido no encontrado: {file_path}")
                return False
        
        if not self.DISCORD_TOKEN:
            print("❌ DISCORD_TOKEN es requerido")
            return False
        
        return True
    
    def print_config_status(self):
        """Imprimir estado actual de la configuración"""
        print("🔧 Estado de Configuración:")
        print(f"   • Token Discord: {'✅ Configurado' if self.DISCORD_TOKEN else '❌ Faltante'}")
        print(f"   • Archivo Events: {'✅ Encontrado' if os.path.exists(self.EVENTS_FILE) else '❌ Faltante'}")
        print(f"   • Archivo NPCs: {'✅ Encontrado' if os.path.exists(self.NPCS_FILE) else '⚠️  Pendiente'}")
        print(f"   • Archivo Books: {'✅ Encontrado' if os.path.exists(self.BOOKS_FILE) else '⚠️  Pendiente'}")