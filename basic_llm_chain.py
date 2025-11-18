import os
import getpass
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Configura API keys (no subas esto a GitHub; usa .gitignore para secrets)
if not os.getenv("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass.getpass("Ingresa tu OpenAI API key: ")

# Inicializa el LLM (usa GPT-3.5-turbo para ahorrar costos; puedes cambiar a gpt-4o)
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)  # Temperature controla la creatividad (0=determinístico, 1=creativo)

# Crea un prompt template con una variable {topic}
prompt = PromptTemplate.from_template("Cuéntame un chiste sobre {topic} en español.")

# Crea el chain: prompt | LLM | parser (para limpiar la salida)
parser = StrOutputParser()
chain = prompt | llm | parser

# Ejecuta el chain con un input
response = chain.invoke({"topic": "gatos"})
print("Respuesta del chain:")
print(response)

# Ejemplo adicional: Pregunta más compleja
prompt_complex = PromptTemplate.from_template("Explica brevemente qué es {concept} para un principiante.")
chain_complex = prompt_complex | llm | parser
response_complex = chain_complex.invoke({"concept": "LangChain"})
print("\nExplicación:")
print(response_complex)