r"""1.7.A — Locator barato: índice de páginas del Proyecto A.

Lee los PDFs de data/raw/ (suelos, tráfico y canteras), llama a gemini-3.5-flash-lite
con el PDF nativo + config/prompts/locator_indice.md, guarda la respuesta cruda por
documento en docs/runs/indice_<documento>_raw.json y arma el candidato
data/raw/indice_proyecto_a.json (esquema_version = indice_v1).

Uso:
    .\.venv\Scripts\python.exe scripts\00_indice_locator.py
"""
from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from pypdf import PdfReader

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
RUNS_DIR = ROOT / "docs" / "runs"
PROMPT_PATH = ROOT / "config" / "prompts" / "locator_indice.md"
SALIDA = RAW_DIR / "indice_proyecto_a.json"

MODELO = "gemini-3.5-flash-lite"
PROYECTO = "Proyecto A"
ESQUEMA_VERSION = "indice_v1"

# Matriz estricta documento -> bloques aplicables (docs/02_contrato_datos.md).
# "prefijo" se usa para regenerar los id: {suelos|trafico|canteras}_{bloque}_{NN}
ENTRADAS = [
    {
        "documento": "estudio_suelos",
        "archivo": "INFORME  DE SUELOS-samana ok.pdf",
        "prefijo": "suelos",
        "bloques_a_buscar": ["calicatas_resumen", "calicatas_anexo", "canteras"],
    },
    {
        "documento": "estudio_trafico",
        "archivo": "2. ESTUDIO DE TRAFICO.pdf",
        "prefijo": "trafico",
        "bloques_a_buscar": ["trafico_ee"],
    },
    {
        "documento": "estudio_canteras",
        "archivo": "dCANTERAS PARA SUBBASE Y BASE SEMENTERIO LA SAMNA.pdf",
        "prefijo": "canteras",
        "bloques_a_buscar": ["canteras"],
    },
]