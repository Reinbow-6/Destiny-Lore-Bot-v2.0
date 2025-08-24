"""
modules/retrieval.py - Sistema de Recuperación de Datos

Este módulo maneja toda la lógica de búsqueda y recuperación de información
del lore de Destiny desde archivos JSONL.
"""

import json
import os
from typing import List, Dict, Any, Optional, Tuple
import re
from difflib import SequenceMatcher

class LoreRetrieval:
    """
    Sistema de recuperación de datos de lore
    Maneja la carga, búsqueda y filtrado de información
    """
    
    def __init__(self, config):
        """Inicializar el sistema con la configuración proporcionada"""
        self.config = config
        self.data = {
            'events': [],
            'npcs': [],
            'books': []
        }
        self.load_all_data()
    
    def load_all_data(self):
        """Cargar todos los archivos de datos disponibles"""
        print("📚 Cargando archivos de datos...")
        
        # Cargar events.jsonl
        events_loaded = self.load_jsonl_file('events')
        
        # Cargar npcs.jsonl (si existe)
        npcs_loaded = self.load_jsonl_file('npcs')
        
        # Cargar books.jsonl (si existe)
        books_loaded = self.load_jsonl_file('books')
        
        print(f"✅ Datos cargados: Events={events_loaded}, NPCs={npcs_loaded}, Books={books_loaded}")
    
    def load_jsonl_file(self, data_type: str) -> int:
        """
        Cargar un archivo JSONL específico
        
        Args:
            data_type: Tipo de datos ('events', 'npcs', 'books')
            
        Returns:
            int: Número de entradas cargadas
        """
        file_paths = self.config.get_data_file_paths()
        file_path = file_paths.get(data_type)
        
        if not file_path or not os.path.exists(file_path):
            print(f"⚠️  Archivo {data_type}.jsonl no encontrado, se omitirá por ahora")
            return 0
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                entries = []
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if line:  # Ignorar líneas vacías
                        try:
                            entry = json.loads(line)
                            entries.append(entry)
                        except json.JSONDecodeError as e:
                            print(f"⚠️  Error en línea {line_num} de {data_type}.jsonl: {e}")
                            continue
                
                self.data[data_type] = entries
                return len(entries)
        
        except Exception as e:
            print(f"❌ Error cargando {data_type}.jsonl: {e}")
            return 0
    
    def search_events(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Buscar eventos relevantes basado en la consulta
        
        Args:
            query: Término de búsqueda
            limit: Máximo número de resultados
            
        Returns:
            Lista de eventos ordenados por relevancia
        """
        if not self.data['events']:
            return []
        
        query_lower = query.lower()
        matches = []
        
        for event in self.data['events']:
            score = self._calculate_event_relevance(event, query_lower)
            
            if score > 0:
                matches.append({
                    'data': event,
                    'score': score,
                    'type': 'event'
                })
        
        # Ordenar por relevancia y devolver top results
        matches.sort(key=lambda x: x['score'], reverse=True)
        return matches[:limit]
    
    def search_npcs(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Buscar NPCs relevantes (implementación futura)
        
        Nota: Esta función está preparada para cuando tengamos npcs.jsonl
        """
        # TODO: Implementar cuando tengamos el archivo npcs.jsonl
        return []
    
    def search_books(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Buscar libros de lore relevantes (implementación futura)
        
        Nota: Esta función está preparada para cuando tengamos books.jsonl
        """
        # TODO: Implementar cuando tengamos el archivo books.jsonl
        return []
    
    def _calculate_event_relevance(self, event: Dict[str, Any], query: str) -> float:
        """
        Calcular relevancia de un evento respecto a la consulta
        
        Args:
            event: Diccionario con datos del evento
            query: Consulta en minúsculas
            
        Returns:
            float: Puntaje de relevancia (0 = no relevante, mayor = más relevante)
        """
        score = 0.0
        
        # Búsqueda en título (peso alto)
        if 'title' in event:
            title_lower = event['title'].lower()
            if query == title_lower:
                score += 10  # Coincidencia exacta
            elif query in title_lower:
                score += 7   # Coincidencia parcial
            else:
                # Similaridad de strings usando SequenceMatcher
                similarity = SequenceMatcher(None, query, title_lower).ratio()
                if similarity > 0.6:
                    score += similarity * 5
        
        # Búsqueda en aliases (peso medio-alto)
        if 'aliases' in event:
            for alias in event.get('aliases', []):
                alias_lower = alias.lower()
                if query == alias_lower:
                    score += 8
                elif query in alias_lower:
                    score += 5
        
        # Búsqueda en descripción corta (peso medio)
        if 'short' in event:
            short_lower = event['short'].lower()
            if query in short_lower:
                score += 3
        
        # Búsqueda en descripción completa (peso bajo)
        if 'description' in event:
            desc_lower = event['description'].lower()
            if query in desc_lower:
                score += 1
        
        # Búsqueda en tags (peso medio)
        if 'tags' in event:
            for tag in event.get('tags', []):
                tag_lower = tag.lower()
                if query == tag_lower:
                    score += 4
                elif query in tag_lower:
                    score += 2
        
        # Bonus por palabras clave específicas de Destiny
        destiny_keywords = [
            'traveler', 'viajero', 'darkness', 'oscuridad', 'light', 'luz',
            'hive', 'guardian', 'guardián', 'cabal', 'vex', 'fallen', 'eliksni',
            'witness', 'testigo', 'oryx', 'savathun', 'xivu arath', 'unveiling'
        ]
        
        for keyword in destiny_keywords:
            if keyword in query:
                # Verificar si este evento está relacionado con la palabra clave
                event_text = f"{event.get('title', '')} {event.get('description', '')} {' '.join(event.get('tags', []))}".lower()
                if keyword in event_text:
                    score += 2
        
        return score
    
    def get_exact_event_match(self, event_name: str) -> Optional[Dict[str, Any]]:
        """
        Buscar coincidencia exacta de un evento por nombre
        
        Args:
            event_name: Nombre exacto del evento a buscar
            
        Returns:
            Diccionario del evento o None si no se encuentra
        """
        event_name_lower = event_name.lower()
        
        for event in self.data['events']:
            # Verificar título
            if event.get('title', '').lower() == event_name_lower:
                return event
            
            # Verificar aliases
            for alias in event.get('aliases', []):
                if alias.lower() == event_name_lower:
                    return event
        
        return None
    
    def get_random_event(self) -> Optional[Dict[str, Any]]:
        """Obtener un evento aleatorio para curiosidades"""
        import random
        
        if not self.data['events']:
            return None
        
        return random.choice(self.data['events'])
    
    def get_stats(self) -> str:
        """Obtener estadísticas del sistema de datos"""
        events_count = len(self.data['events'])
        npcs_count = len(self.data['npcs'])
        books_count = len(self.data['books'])
        
        return f"{events_count} eventos, {npcs_count} NPCs, {books_count} libros"
    
    def get_available_data_types(self) -> List[str]:
        """Obtener tipos de datos disponibles"""
        available = []
        if self.data['events']:
            available.append('events')
        if self.data['npcs']:
            available.append('npcs')
        if self.data['books']:
            available.append('books')
        return available