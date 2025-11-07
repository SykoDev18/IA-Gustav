"""Coordinación de dos agentes para analizar un PDF y buscar enlaces relacionados.

Agente 1 (lector de PDF):
    - Solicita la ruta del PDF al usuario.
    - Extrae el texto de la primera página y lo envía al agente 2.
    - Recibe la temática estimada y los primeros 10 enlaces encontrados.

Agente 2 (clasificador y buscador):
    - Clasifica el texto recibido usando un modelo basado en transformadores.
    - Selecciona la temática con mayor probabilidad.
    - Realiza una búsqueda en Internet y devuelve los enlaces al agente 1.
"""
from __future__ import annotations

import logging
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, List, Tuple

import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader
from transformers import pipeline

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

TEMATICAS = ("economía", "política", "deportes", "tecnología", "salud")


def normalizar_tematica(etiqueta: str) -> str:
    """Normaliza la etiqueta a minúsculas sin tildes para comparación simple."""
    return etiqueta.lower().replace("í", "i").replace("á", "a").replace("é", "e").replace(
        "ó", "o"
    ).replace("ú", "u")


@dataclass
class AgentePDF:
    nombre: str = "Agente 1"
    tematicas_validas: Tuple[str, ...] = TEMATICAS

    def solicitar_ruta_pdf(self) -> Path:
        ruta = input(
            "Introduce la ruta al PDF con temática de economía, política, deportes, tecnología o salud: "
        ).strip()
        path = Path(ruta)
        if not path.is_file():
            raise FileNotFoundError(f"El archivo '{ruta}' no existe o no es accesible.")
        if path.suffix.lower() != ".pdf":
            raise ValueError("El archivo debe tener extensión .pdf")
        logging.info("%s recibió la ruta del PDF: %s", self.nombre, path)
        return path

    def leer_primera_pagina(self, ruta_pdf: Path) -> str:
        reader = PdfReader(str(ruta_pdf))
        if not reader.pages:
            raise ValueError("El PDF no contiene páginas.")
        texto = reader.pages[0].extract_text() or ""
        texto = texto.strip()
        if not texto:
            raise ValueError(
                "No se pudo extraer texto de la primera página. Asegúrate de que el PDF contenga texto seleccionable."
            )
        logging.info("%s extrajo %d caracteres de la primera página.", self.nombre, len(texto))
        return texto

    def presentar_resultados(self, tema: str, enlaces: Iterable[str]) -> None:
        print("\nRESULTADOS DEL ANÁLISIS")
        print(f"- Temática estimada: {tema}")
        print("- Enlaces sugeridos:")
        for indice, enlace in enumerate(enlaces, 1):
            print(f"  {indice:2d}. {enlace}")


@dataclass
class AgenteClasificadorBuscador:
    nombre: str = "Agente 2"
    modelo_transformer: str = "valhalla/distilbart-mnli-12-1"
    tematicas: Tuple[str, ...] = TEMATICAS
    _clasificador: pipeline = field(init=False, repr=False)
    _sesion_http: requests.Session = field(init=False, repr=False)

    def __post_init__(self) -> None:
        logging.info("%s está cargando el modelo %s...", self.nombre, self.modelo_transformer)
        self._clasificador = pipeline(
            task="zero-shot-classification",
            model=self.modelo_transformer,
            hypothesis_template="Este texto trata sobre {}.",
        )
        self._sesion_http = requests.Session()
        self._sesion_http.headers.update(
            {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
            }
        )
        logging.info("%s cargó el modelo correctamente.", self.nombre)

    def procesar_texto(self, texto: str) -> Tuple[str, List[str]]:
        tema = self._clasificar(texto)
        enlaces = self._buscar_enlaces(tema)
        return tema, enlaces

    def _clasificar(self, texto: str) -> str:
        logging.info("%s está clasificando el texto recibido...", self.nombre)
        resultado = self._clasificador(
            sequences=texto,
            candidate_labels=list(self.tematicas),
            multi_label=False,
        )
        etiqueta = resultado["labels"][0]
        logging.info("%s identificó la temática '%s' con probabilidad %.2f", self.nombre, etiqueta, resultado["scores"][0])
        return etiqueta

    def _buscar_enlaces(self, tema: str, limite: int = 10) -> List[str]:
        logging.info("%s está buscando enlaces relacionados con '%s'...", self.nombre, tema)
        consulta = f"{tema} noticias"
        respuesta = self._sesion_http.get("https://duckduckgo.com/html/", params={"q": consulta}, timeout=15)
        respuesta.raise_for_status()
        sopa = BeautifulSoup(respuesta.text, "html.parser")
        enlaces: List[str] = []
        for enlace in sopa.select("a.result__a"):
            href = enlace.get("href")
            if not href:
                continue
            enlaces.append(href)
            if len(enlaces) >= limite:
                break
        logging.info("%s obtuvo %d enlaces.", self.nombre, len(enlaces))
        return enlaces


class CoordinadorActividadDos:
    def __init__(self) -> None:
        self.agente_pdf = AgentePDF()
        self.agente_clasificador = AgenteClasificadorBuscador()

    def ejecutar(self) -> None:
        try:
            ruta_pdf = self.agente_pdf.solicitar_ruta_pdf()
            texto = self.agente_pdf.leer_primera_pagina(ruta_pdf)
            tema, enlaces = self.agente_clasificador.procesar_texto(texto)
            self.agente_pdf.presentar_resultados(tema, enlaces)
        except Exception as error:  # noqa: BLE001 - queremos mostrar el mensaje al usuario final
            logging.error("Ocurrió un error: %s", error)
            sys.exit(1)


def main() -> None:
    print("Bienvenido a la Actividad #2: análisis de PDFs por agentes.")
    coordinador = CoordinadorActividadDos()
    coordinador.ejecutar()


if __name__ == "__main__":
    main()
