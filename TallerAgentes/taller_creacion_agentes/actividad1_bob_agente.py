"""Agente Bob para el juego piedra, papel o tijeras.

Bob solicita la jugada al usuario y espera la respuesta generada por Alice
para determinar y mostrar quién gana la ronda.
"""
from __future__ import annotations

from enum import Enum
from typing import Optional

from uagents import Agent, Context, Model

# Dirección de Alice (derivada de su semilla)
ALICE_ADDRESS = "agent1qtkp83xdzjn6pupps8jj309mu5km6h58cgcwzl3afw9frrnmqhk9kwrur80"


class MoveSubmission(Model):
    """Mensaje enviado por Bob con su jugada."""

    move: str
    round_id: int


class MoveResult(Model):
    """Mensaje enviado por Alice con su jugada aleatoria."""

    alice_move: str
    round_id: int


class Movimiento(Enum):
    """Representa las jugadas permitidas en el juego."""

    PIEDRA = "piedra"
    PAPEL = "papel"
    TIJERAS = "tijeras"

    @classmethod
    def desde_texto(cls, valor: str) -> "Movimiento":
        valor_normalizado = valor.strip().lower()
        for movimiento in cls:
            if movimiento.value == valor_normalizado:
                return movimiento
        raise ValueError("Entrada no válida. Escribe 'piedra', 'papel' o 'tijeras'.")

    def vence_a(self, otro: "Movimiento") -> bool:
        victorias = {
            Movimiento.PIEDRA: Movimiento.TIJERAS,
            Movimiento.PAPEL: Movimiento.PIEDRA,
            Movimiento.TIJERAS: Movimiento.PAPEL,
        }
        return victorias[self] == otro


class GameState:
    """Mantiene el estado de la partida para Bob."""

    def __init__(self) -> None:
        self.waiting: bool = False
        self.pending_move: Optional[Movimiento] = None
        self.round_id: int = 0


game_state = GameState()


bob = Agent(
    name="Bob",
    seed="actividad1-bob-semilla",
    port=8100,
    endpoint=["http://127.0.0.1:8100/submit"],
)


@bob.on_interval(period=2.0)
async def solicitar_jugada(ctx: Context) -> None:
    """Solicita la jugada al usuario si no se está esperando respuesta."""
    if game_state.waiting:
        return

    eleccion = input("👉 Bob, ingresa tu jugada (piedra, papel o tijeras): ")
    try:
        movimiento = Movimiento.desde_texto(eleccion)
    except ValueError as exc:
        print(exc)
        return

    game_state.round_id += 1
    game_state.pending_move = movimiento
    game_state.waiting = True

    print(
        f"Bob envió su jugada '{movimiento.value}' a Alice. Esperando la respuesta de la ronda {game_state.round_id}..."
    )
    await ctx.send(
        ALICE_ADDRESS,
        MoveSubmission(move=movimiento.value, round_id=game_state.round_id),
    )


@bob.on_message(model=MoveResult)
async def recibir_resultado(ctx: Context, sender: str, msg: MoveResult) -> None:
    """Recibe la jugada de Alice, determina el ganador y muestra el resultado."""
    if not game_state.waiting or msg.round_id != game_state.round_id:
        ctx.logger.warning(
            "Se recibió una respuesta inesperada o de una ronda anterior. Se ignora el mensaje."
        )
        return

    if game_state.pending_move is None:
        ctx.logger.error("No hay jugada pendiente almacenada. Se cancela la ronda actual.")
        game_state.waiting = False
        return

    try:
        jugada_alice = Movimiento.desde_texto(msg.alice_move)
    except ValueError:
        ctx.logger.error("Alice envió una jugada desconocida. Se cancela la ronda actual.")
        game_state.waiting = False
        return

    jugada_bob = game_state.pending_move
    ganador = _determinar_ganador(jugada_bob, jugada_alice)

    print("\n🪨 RESULTADO DE LA RONDA 🪨")
    print(f"- Bob: {jugada_bob.value}")
    print(f"- Alice: {jugada_alice.value}")

    if ganador is None:
        print("Empate. Ambos eligieron la misma jugada.")
    else:
        print(f"El ganador es: {ganador}!")

    print("\nPuedes jugar otra ronda cuando quieras.\n")
    game_state.waiting = False
    game_state.pending_move = None


def _determinar_ganador(
    jugada_bob: Movimiento, jugada_alice: Movimiento
) -> Optional[str]:
    if jugada_bob == jugada_alice:
        return None
    if jugada_bob.vence_a(jugada_alice):
        return "Bob"
    return "Alice"


if __name__ == "__main__":
    print(f"Bob está listo en la dirección: {bob.address}")
    bob.run()
