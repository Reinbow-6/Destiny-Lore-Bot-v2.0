# 🎭 Destiny Lore Bot v2.0

> *Cronista de la Torre - Guardián de las historias que han forjado nuestro universo*

Un bot de Discord especializado en el lore de Destiny, con personalidad inspirada en **The Speaker**, diseñado para compartir conocimientos ancestrales del universo de Destiny de manera inteligente y contextualizada.

## 🌟 Características Principales

- 🔍 **Búsqueda Inteligente**: Sistema avanzado de relevancia para encontrar información precisa
- 🎭 **Personalidad Inmersiva**: Cronista histórico inspirado en The Speaker
- 🧩 **Arquitectura Modular**: Código organizado y fácil de expandir
- 📚 **Base de Conocimientos**: Datos curados de eventos, NPCs y libros de lore
- ⚡ **Respuestas Rápidas**: Sistema optimizado para consultas instantáneas

## 🎮 Comandos Disponibles

### 📜 Comandos de Lore
```
!lore-event [evento]     # Consultar eventos específicos
!lore-npc [npc]          # Consultar NPCs (próximamente)
!lore-book [libro]       # Consultar libros de lore (próximamente)
!curiosidad              # Descubrir misterios aleatorios
```

### 🛠️ Comandos Utilitarios
```
!info                    # Información del bot y ayuda
!eventos [límite]        # Lista de eventos disponibles
!stats                   # Estadísticas del sistema
!version                 # Información de versión
```

### 💡 Ejemplos de Uso
```
!lore-event Unveiling    # Historia del Unveiling
!lore-event Collapse     # Información sobre el Colapso
!curiosidad              # Misterio cósmico aleatorio
!eventos 15              # Ver 15 eventos de la base de datos
```

## 🚀 Instalación y Configuración

### Requisitos Previos
- Python 3.8 o superior
- Token de bot de Discord
- Git (para clonar el repositorio)

### Instalación
```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/destiny-lore-bot.git
cd destiny-lore-bot

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Edita .env y añade tu DISCORD_TOKEN
```

### Configuración
1. **Crear un bot en Discord:**
   - Ve a [Discord Developer Portal](https://discord.com/developers/applications)
   - Crea una nueva aplicación
   - Ve a la sección "Bot" y crea un bot
   - Copia el token y añádelo al archivo `.env`

2. **Configurar permisos del bot:**
   - Send Messages
   - Use Slash Commands
   - Embed Links
   - Read Message History
   - Add Reactions

3. **Ejecutar el bot:**
```bash
python main.py
```

## 📁 Estructura del Proyecto

```
destiny-lore-bot/
├── main.py                    # Punto de entrada principal
├── config.py                  # Configuración centralizada
├── requirements.txt           # Dependencias
├── data/                      # Archivos de datos
│   ├── events.jsonl          # Base de datos de eventos
│   ├── npcs.jsonl            # Base de datos de NPCs (futuro)
│   └── books.jsonl           # Base de datos de libros (futuro)
├── modules/                   # Módulos del sistema
│   ├── retrieval.py          # Sistema de búsqueda
│   ├── dialogue.py           # Sistema de diálogo IA (futuro)
│   └── bungie_client.py      # Cliente API Bungie (futuro)
├── commands/                  # Comandos del bot
│   ├── lore_commands.py      # Comandos de lore
│   └── utility_commands.py   # Comandos utilitarios
└── utils/                     # Utilidades (futuro)
```

## 🎯 Roadmap

### ✅ Versión 2.0 (Actual)
- [x] Sistema modular de comandos
- [x] Búsqueda inteligente de eventos
- [x] Personalidad de cronista histórico
- [x] Comandos utilitarios básicos

### 🚧 Versión 2.1 (Próxima)
- [ ] Comando `!dialogar` con IA conversacional
- [ ] Soporte para NPCs y libros de lore
- [ ] Búsqueda semántica avanzada
- [ ] Sistema de favoritos por usuario

### 🔮 Versión 3.0 (Futuro)
- [ ] Integración con API de Bungie
- [ ] Búsqueda vectorial con embeddings
- [ ] Persistencia de conversaciones
- [ ] Dashboard web de administración

## 🛠️ Desarrollo

### Estructura de Datos
Los datos se almacenan en formato JSONL para facilidad de mantenimiento:

```json
{
  "id": "event_0001",
  "type": "event", 
  "title": "Unveiling",
  "aliases": ["The Unveiling"],
  "short": "Resumen corto del evento",
  "description": "Descripción completa...",
  "tags": ["darkness", "unveiling", "gardener"],
  "source": "Ishtar Collective",
  "language": "en"
}
```

### Contribuir
1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Añadir nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📝 Changelog

### v2.0.0 - Reestructuración Completa
- Nueva arquitectura modular
- Sistema de búsqueda por relevancia
- Personalidad de cronista mejorada
- Comandos organizados en cogs
- Configuración centralizada

### v1.0.0 - Versión Inicial
- Comandos básicos de lore
- Integración con Hugging Face
- Traducción automática
- Deploy en Railway

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Especialmente útiles:
- Nuevos datos de lore en formato JSONL
- Mejoras en el sistema de búsqueda
- Nuevos comandos y funcionalidades
- Correcciones de bugs y optimizaciones

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver `LICENSE` para más detalles.

## 🙏 Agradecimientos

- **Bungie** por crear el universo de Destiny
- **Ishtar Collective** por su increíble trabajo documentando el lore
- **Comunidad de Destiny** por mantener viva la pasión por la historia

---

*"En la oscuridad, la Luz encuentra su camino."* - The Speaker

**¿Encontraste un bug o tienes una sugerencia?** [Abre un issue](https://github.com/tu-usuario/destiny-lore-bot/issues)