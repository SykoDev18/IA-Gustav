'''

    Bob ahora guarda en memoria lo que recibe de Alice y Gus.

    Cuando ya tiene ambos números, hace la división Alice/Gus.

    Se evita división entre cero.

'''

# Imports
from uagents import Model, Agent, Context, Bureau
import random

# Class for the message
class Message(Model):
    message: str

# Create agents named Alice, Bob, and Gus
alice = Agent(
    name="Alice",
    seed="igfdba9pub4590bgdbgdfjbgdlkhbkdhbdhkd89ht"
)
bob = Agent(
    name="Bob",
    seed="ldsjbg9bqw7bt390bsbdgjfsbgkdfgiseht8h0agh"
)
gus = Agent(
    name="Gus",
    seed="gus9384ghs8gh34h8gs8hg38hg3hg8h3g8h38gh"
)

# ---------- ALICE ----------
@alice.on_message(model=Message)
async def alice_message_handler(ctx: Context, sender: str, msg: Message):
    ctx.logger.info(f"Alice recibió: '{msg.message}'")

    # Genera número aleatorio para Bob
    num_limite = int(input("Dame el valor máximo para Alice: "))
    msg = Message(message=str(random.randint(1, num_limite)))
    await ctx.send(bob.address, msg)

# ---------- GUS ----------
@gus.on_message(model=Message)
async def alice_message_handler(ctx: Context, sender: str, msg: Message):
    # Gus manda un número aleatorio a Bob cada cierto tiempo
    numero = random.randint(1, 9)  # evitar división entre 0
    ctx.logger.info(f"Gus envió: {numero}")
    msg = Message(message=str(numero))
    await ctx.send(bob.address, msg)


# ---------- BOB ----------
@bob.on_interval(period=4.0)
async def start_conversation(ctx: Context):
    msg = Message(message="Hola Alice y Gus, mándenme números!")
    await ctx.send(alice.address, msg)
    await ctx.send(gus.address, msg)

# Bob guarda los últimos valores recibidos
bob_memory = {"alice": None, "gus": None}

@bob.on_message(model=Message)
async def bob_message_handler(ctx: Context, sender: str, msg: Message):
    global bob_memory

    if sender == alice.address:
        bob_memory["alice"] = int(msg.message)
        ctx.logger.info(f"Bob recibió de Alice: {msg.message}")
    elif sender == gus.address:
        bob_memory["gus"] = int(msg.message)
        ctx.logger.info(f"Bob recibió de Gus: {msg.message}")

    # Si Bob ya tiene ambos datos, hace la división
    if bob_memory["alice"] is not None and bob_memory["gus"] is not None:
        a = bob_memory["alice"]
        g = bob_memory["gus"]
        if g != 0:
            ctx.logger.info(f"Bob calculó: {a} / {g} = {a / g}")
        else:
            ctx.logger.info("Bob no pudo dividir entre 0")

        # Reset para esperar nuevos valores
        bob_memory = {"alice": None, "gus": None}

# ---------- BUREAU ----------
bureau = Bureau()
bureau.add(alice)
bureau.add(bob)
bureau.add(gus)

if __name__ == "__main__":
    bureau.run()
