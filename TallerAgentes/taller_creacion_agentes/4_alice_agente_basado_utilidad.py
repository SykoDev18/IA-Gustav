# Imports
from uagents import Model, Agent, Context

# Class for the message
class Message(Model):
    message: str

# Crear agente Alice
alice = Agent(
    name="Alice",
    seed="khavaioghgjabougrvbosubvisgvgjfkf",
    port=8000,
    endpoint=["http://127.0.0.1:8000/submit"]
)

# Manejo de mensajes recibidos
@alice.on_message(model=Message)
async def alice_message_handler(ctx: Context, sender: str, msg: Message):
    # Si el mensaje recibido contiene un análisis, Alice lo imprime en pantalla
    if "Análisis" in msg.message or "stars" in msg.message:
        print(f"\n📢 Alice recibió el análisis de Bob: {msg.message}\n")
    else:
        # Si no es análisis, pedimos texto al usuario y lo enviamos a Bob
        print(f"Alice recibió de Bob: '{msg.message}'")
        respuesta = input("👉 Escribe tu opinión de la película: ")
        msg_out = Message(message=respuesta)
        await ctx.send(sender, msg_out)

# Ejecutar
if __name__ == "__main__":
    alice.run()
