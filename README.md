# Destiny Lore Bot v2.0 - Estructura del Proyecto

## 📁 Organización de Archivos

```
destiny-lore-bot/
├── main.py                    # 🚀 Punto de entrada principal
├── config.py                  # ⚙️ Configuración centralizada
├── requirements.txt           # 📋 Dependencias de Python
├── README.md                  # 📖 Documentación del proyecto
├── .env.example              # 🔐 Plantilla de variables de entorno
├── .gitignore                # 🚫 Archivos a ignorar en Git
│
├── data/                     # 📚 Archivos de datos
│   ├── events.jsonl          # 📜 Tu archivo actual de eventos
│   ├── npcs.jsonl            # 👥 NPCs (futuro)
│   └── books.jsonl           # 📖 Libros de lore (futuro)
│
├── modules/                  # 🧩 Módulos del sistema
│   ├── __init__.py
│   ├── retrieval.py          # 🔍 Sistema de búsqueda
│   ├── dialogue.py           # 🗣️ Sistema de diálogo IA (futuro)
│   └── bungie_client.py      # 🌐 Cliente API Bungie (futuro)
│
├── commands/                 # 🎮 Comandos del bot
│   ├── __init__.py
│   ├── lore_commands.py      # 📜 Comandos de lore
│   └── utility_commands.py   # 🛠️ Comandos utilitarios
│
├── utils/                    # 🔧 Utilidades
│   ├── __init__.py
│   ├── embed_helper.py       # 💎 Helpers para embeds (futuro)
│   └── text_processing.py    # 📝 Procesamiento de texto (futuro)
│
└── tests/                    # 🧪 Tests (futuro)
    ├── __init__.py
    ├── test_retrieval.py
    └── test_commands.py
```

## 🚀 Configuración Inicial

### 1. Variables de Entorno (.env)
```bash
# Discord
DISCORD_TOKEN=tu_token_de_discord_aqui

# APIs (futuro uso)
HUGGINGFACE_API_KEY=tu_key_de_hf_aqui
BUNGIE_API_KEY=tu_key_de_bungie_aqui
```

### 2. Instalación
```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar el bot
python main.py
```

## 📋 Comandos Implementados

### ✅ Funcionales Ahora
- `!lore-event [evento]` - Consultar eventos específicos
- `!curiosidad` - Misterio aleatorio del lore
- `!info` - Información del bot y comandos
- `!eventos [límite]` - Lista de eventos disponibles
- `!stats` - Estadísticas del sistema
- `!version` - Información de versión

### 🚧 En Desarrollo
- `!lore-npc [npc]` - Consultar NPCs (requiere npcs.jsonl)
- `!lore-book [libro]` - Consultar libros (requiere books.jsonl)
- `!dialogar [prompt]` - Conversación con IA (próxima versión)

## 🎯 Características Principales

### 🔍 Sistema de Búsqueda Inteligente
- Búsqueda por relevancia con puntajes
- Coincidencias exactas y aproximadas
- Búsqueda en títulos, aliases, descripciones y tags
- Bonus por palabras clave de Destiny

### 🎭 Personalidad del Cronista
- Inspirado en The Speaker
- Tono solemne y sabio
- Respuestas contextualizadas
- Citas y reflexiones históricas

### 🏗️ Arquitectura Modular
- Separación clara de responsabilidades
- Fácil expansión y mantenimiento
- Configuración centralizada
- Manejo robusto de errores

## 🛠️ Próximos Pasos (Roadmap)

### Fase 1: Completar Fundamentos
1. ✅ Crear estructura modular
2. ✅ Implementar comandos básicos
3. ⏳ Crear archivos npcs.jsonl y books.jsonl
4. ⏳ Implementar comandos de NPC y libros

### Fase 2: IA Conversacional
1. ⏳ Módulo dialogue.py
2. ⏳ Comando !dialogar
3. ⏳ Integración con LLM
4. ⏳ Memoria de conversaciones

### Fase 3: Funcionalidades Avanzadas
1. ⏳ Búsqueda semántica con embeddings
2. ⏳ Cliente de API de Bungie
3. ⏳ Cache inteligente
4. ⏳ Sistema de reacciones

### Fase 4: Pulimiento
1. ⏳ Tests automatizados
2. ⏳ Logging avanzado
3. ⏳ Documentación completa
4. ⏳ Optimización de rendimiento

## 💡 Beneficios de Esta Estructura

### Para el Aprendizaje
- **Modularidad:** Cada archivo tiene una responsabilidad clara
- **Progresión:** Funcionalidades básicas primero, luego avanzadas
- **Comentarios:** Código documentado para entender cada parte
- **Escalabilidad:** Fácil añadir nuevas funcionalidades

### Para el Mantenimiento
- **Separación de Concerns:** Lógica separada por módulos
- **Configuración Centralizada:** Todo en config.py
- **Manejo de Errores:** Sistema robusto de error handling
- **Testing Ready:** Estructura preparada para pruebas

## 🎮 Uso Actual

Con tu events.jsonl actual, el bot ya puede:
- Buscar eventos por nombre (ej: `!lore-event Unveiling`)
- Mostrar curiosidades aleatorias (`!curiosidad`)
- Listar eventos disponibles (`!eventos`)
- Mostrar estadísticas del sistema (`!stats`)

¡Tu bot está listo para funcionar con esta nueva arquitectura!