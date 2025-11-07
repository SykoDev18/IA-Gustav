# Imports
from uagents import Model, Agent, Context
from transformers import pipeline

# Cargamos el modelo multilingüe
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="nlptown/bert-base-multilingual-uncased-sentiment"
)

# Dirección de Alice
ALICE_ADDRESS = "agent1qtkp83xdzjn6pupps8jj309mu5km6h58cgcwzl3afw9frrnmqhk9kwrur80"

# Class for the message
class Message(Model):
    message: str

# Crear agente Bob
bob = Agent(
    name="Bob",
    seed="kjbgfsipzwvgpifdsfncoerubcgbjbgfj",
    port=8001,
    endpoint=["http://127.0.0.1:8001/submit"]
)

# Bob inicia la conversación con Alice
@bob.on_interval(period=2.0)
async def start_conversation(ctx: Context):
    msg = Message(message="Hola, Alice! Escribe tu opinión y yo la analizaré en puntaje de 1 a 5 estrellas.")
    await ctx.send(ALICE_ADDRESS, msg)

# Bob recibe mensajes y los analiza
@bob.on_message(model=Message)
async def bob_message_handler(ctx: Context, sender: str, msg: Message):
    ctx.logger.info(f"Bob recibió de Alice: {msg.message}")

    # Analizar sentimientos
    results = sentiment_pipeline(msg.message)
    resultado = results[0]  # ej: {'label': '4 stars', 'score': 0.87}

    # Formatear el análisis
    analysis = f"Análisis: {resultado['label']} con confianza {resultado['score']:.2f}"

    # Mandar resultado a Alice
    response = Message(message=analysis)
    await ctx.send(ALICE_ADDRESS, response)

# Ejecutar
if __name__ == "__main__":
    bob.run()
