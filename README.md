# Chain Básico con LangChain

Este proyecto demuestra cómo crear un chain básico con LangChain para interactuar con modelos de OpenAI.

## 📋 Arquitectura y Componentes

- **Prompt Template**: Una plantilla para generar instrucciones dinámicas al LLM con variables personalizables.
- **LLM**: Modelo de OpenAI (`gpt-3.5-turbo`) para generar texto.
- **Output Parser**: Procesa y limpia la salida del modelo.
- **Chain**: Secuencia simple: `prompt → LLM → parser` (para salida limpia).

> **Nota**: Este es un ejemplo de generación pura basada en prompts. No incluye retrieval ni bases de datos vectoriales.

## 🚀 Instrucciones para Instalar y Ejecutar

### 1. Instalar dependencias

```bash
pip install langchain langchain-openai
```

### 2. Configurar la API key de OpenAI

Tienes tres opciones:

**Opción A - Variable de entorno (Recomendado para desarrollo):**
```powershell
$env:OPENAI_API_KEY = "sk-tu-api-key-aqui"
python basic_llm_chain.py
```

**Opción B - Ingresar manualmente:**
```bash
python basic_llm_chain.py
```
El script te pedirá que ingreses tu API key cuando lo ejecutes.

**Opción C - Usar archivo `.env` (Opcional):**
1. Instala `python-dotenv`: `pip install python-dotenv`
2. Edita el archivo `.env` y agrega tu API key:
   ```
   OPENAI_API_KEY=sk-tu-api-key-aqui
   ```
3. Agrega `from dotenv import load_dotenv` y `load_dotenv()` al inicio del script.

### 3. Ejecutar el código

```bash
python basic_llm_chain.py
```

## 🔑 Obtener tu API Key

1. Ve a [OpenAI API Keys](https://platform.openai.com/api-keys)
2. Inicia sesión con tu cuenta de OpenAI
3. Crea una nueva API key
4. Cópiala (solo la verás una vez)

## 💡 Ejemplos en Acción

### Ejemplo 1: Generación de chistes
```python
Input: {"topic": "gatos"}
Output: Un chiste sobre gatos en español
```

### Ejemplo 2: Explicaciones conceptuales
```python
Input: {"concept": "LangChain"}
Output: Explicación simple de qué es LangChain para principiantes
```

## 📁 Estructura del Proyecto

```
AREP_LANGCHAIN_INTRO_LAB/
├── basic_llm_chain.py    # Script principal con el chain básico
├── .env                  # Archivo para variables de entorno (opcional)
└── README.md             # Este archivo
```

## ⚠️ Notas de Seguridad

- **Nunca subas tu API key a GitHub** - Asegúrate de agregar `.env` a tu `.gitignore`
- La API key de OpenAI tiene costos asociados - monitorea tu uso en el dashboard de OpenAI
- `gpt-3.5-turbo` es más económico que `gpt-4` para pruebas y desarrollo

## 🛠️ Personalización

Puedes modificar el comportamiento del LLM ajustando estos parámetros:

```python
llm = ChatOpenAI(
    model="gpt-3.5-turbo",  # Cambia a "gpt-4" para mejor calidad
    temperature=0.7          # 0 = determinístico, 1 = creativo
)
```

## 📚 Recursos Adicionales

- [Documentación de LangChain](https://python.langchain.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [LangChain Prompt Templates](https://python.langchain.com/docs/modules/model_io/prompts/)