"""Juego de piedra, papel o tijeras coordinado entre dos agentes.

Agente 1: Solicita la jugada al usuario y se encarga de evaluar el resultado.
Agente 2: Genera una jugada aleatoria y la comunica al agente 1.
"""
from __future__ import annotations

import random
from dataclasses import dataclass
from enum import Enum
from typing import Optional



class Movimiento(Enum):
    """Representa las jugadas permitidas en el juego."""

    PIEDRA = "piedra"
    PAPEL = "papel"
    TIJERAS = "tijeras"

    @classmethod
    def desde_texto(cls, valor: str) -> "Movimiento":
        """Convierte la entrada del usuario en un movimiento válido."""
        valor_normalizado = valor.strip().lower()
        for movimiento in cls:
            if movimiento.value == valor_normalizado:
                return movimiento
        raise ValueError(
            "Entrada no válida. Escribe 'piedra', 'papel' o 'tijeras'."
        )

    def vence_a(self, otro: "Movimiento") -> bool:
        """Indica si el movimiento actual vence al movimiento recibido."""
        victorias = {
            Movimiento.PIEDRA: Movimiento.TIJERAS,
            Movimiento.PAPEL: Movimiento.PIEDRA,
            Movimiento.TIJERAS: Movimiento.PAPEL,
        }
        return victorias[self] == otro


@dataclass
class AgenteUsuario:
    nombre: str = "Agente 1"

    def obtener_jugada(self) -> Movimiento:
        while True:
            eleccion = input(
                f"{self.nombre}, ingresa tu jugada (piedra, papel o tijeras): "
            )
            try:
                movimiento = Movimiento.desde_texto(eleccion)
                print(f"{self.nombre} eligió: {movimiento.value}")
                return movimiento
            except ValueError as exc:
                print(exc)

    def recibir_jugada_oponente(self, movimiento: Movimiento) -> None:
        print(
            f"{self.nombre} recibió la jugada del Agente 2: {movimiento.value}"
        )


@dataclass
class AgenteAleatorio:
    nombre: str = "Agente 2"
    generador: random.Random = random.Random()

    def obtener_jugada(self) -> Movimiento:
        movimiento = self.generador.choice(list(Movimiento))
        print(f"{self.nombre} eligió: {movimiento.value}")
        return movimiento


class JuegoPiedraPapelTijeras:
    """Coordina la interacción entre dos agentes."""

    def __init__(self, agente_usuario: AgenteUsuario, agente_aleatorio: AgenteAleatorio):
        self.agente_usuario = agente_usuario
        self.agente_aleatorio = agente_aleatorio

    def jugar_ronda(self) -> None:
        jugada_usuario = self.agente_usuario.obtener_jugada()
        jugada_agente = self.agente_aleatorio.obtener_jugada()
        self.agente_usuario.recibir_jugada_oponente(jugada_agente)

        ganador = self._determinar_ganador(jugada_usuario, jugada_agente)
        self._anunciar_resultado(jugada_usuario, jugada_agente, ganador)

    @staticmethod
    def _determinar_ganador(
        jugada_usuario: Movimiento, jugada_agente: Movimiento
    ) -> Optional[str]:
        if jugada_usuario == jugada_agente:
            return None
        if jugada_usuario.vence_a(jugada_agente):
            return "Agente 1"
        return "Agente 2"

    def _anunciar_resultado(
        self, jugada_usuario: Movimiento, jugada_agente: Movimiento, ganador: Optional[str]
    ) -> None:
        print("\nRESULTADO DE LA RONDA")
        print(
            f"- {self.agente_usuario.nombre}: {jugada_usuario.value}\n"
            f"- {self.agente_aleatorio.nombre}: {jugada_agente.value}"
        )

        if ganador is None:
            print("Empate. Ambos agentes eligieron la misma jugada.")
        else:
            print(f"El ganador es: {ganador}!")


def main() -> None:
    juego = JuegoPiedraPapelTijeras(AgenteUsuario(), AgenteAleatorio())
    print("Bienvenido al juego de piedra, papel o tijeras entre agentes.")
    juego.jugar_ronda()


if __name__ == "__main__":
    main()
