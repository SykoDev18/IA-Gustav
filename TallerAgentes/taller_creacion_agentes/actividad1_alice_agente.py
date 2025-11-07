"""Agente Alice para el juego piedra, papel o tijeras.

Alice recibe la jugada de Bob, elige una jugada aleatoria y le devuelve
el resultado para que Bob determine al ganador.
"""
from __future__ import annotations

import random
from enum import Enum

from uagents import Agent, Context, Model


class MoveSubmission(Model):
    """Mensaje que espera Alice con la jugada de Bob."""

    move: str
    round_id: int


class MoveResult(Model):
    """Mensaje de respuesta que Alice envía a Bob con su jugada."""

    alice_move: str
    round_id: int


class Movimiento(Enum):
    """Jugadas posibles del juego."""

    PIEDRA = "piedra"
    PAPEL = "papel"
    TIJERAS = "tijeras"


alice = Agent(
    name="Alice",
    seed="actividad1-alice-semilla",
    port=8101,
    endpoint=["http://127.0.0.1:8101/submit"],
)


@alice.on_message(model=MoveSubmission)
async def generar_respuesta(ctx: Context, sender: str, msg: MoveSubmission) -> None:
    """Genera una jugada aleatoria y la envía de vuelta a Bob."""
    try:
        Movimiento(msg.move)
    except ValueError:
        ctx.logger.error("Bob envió una jugada inválida. No se envía respuesta.")
        return

    jugada_alice = random.choice(list(Movimiento))
    ctx.logger.info(
        "Alice recibió la ronda %s de Bob y eligió %s.", msg.round_id, jugada_alice.value
    )

    await ctx.send(
        sender,
        MoveResult(alice_move=jugada_alice.value, round_id=msg.round_id),
    )


if __name__ == "__main__":
    print(f"Alice está lista en la dirección: {alice.address}")
    alice.run()
