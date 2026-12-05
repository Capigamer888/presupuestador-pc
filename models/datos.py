"""Acceso a datos en SQLite para el presupuestador de armado de PC.

Este es el único módulo de la aplicación que utiliza sqlite3.
"""

from __future__ import annotations

from contextlib import closing
import os
from pathlib import Path
import sqlite3

if os.environ.get("VERCEL"):
    RUTA_BD = Path("/tmp/datos.db")
else:
    RUTA_BD = Path(__file__).resolve().parent.parent / "datos.db"


def _conectar() -> sqlite3.Connection:
    """Abre una conexión a la base de datos SQLite configurada."""
    conn = sqlite3.connect(RUTA_BD)
    conn.row_factory = sqlite3.Row
    return conn


def inicializar_bd() -> None:
    """Crea las tablas requeridas y el registro inicial de configuración si no existen."""
    with closing(_conectar()) as conn:
        with conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS configuracion (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    presupuesto_cop INTEGER NOT NULL DEFAULT 0,
                    capacidad_fuente_w INTEGER NOT NULL DEFAULT 0
                )
                """
            )
            conn.execute(
                """
                INSERT OR IGNORE INTO configuracion (id, presupuesto_cop, capacidad_fuente_w)
                VALUES (1, 0, 0)
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS componentes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    categoria TEXT NOT NULL,
                    precio_cop INTEGER NOT NULL,
                    consumo_w INTEGER NOT NULL
                )
                """
            )


def obtener_configuracion() -> dict:
    """Retorna la configuración general del armado como un diccionario plano."""
    with closing(_conectar()) as conn:
        fila = conn.execute(
            """
            SELECT presupuesto_cop, capacidad_fuente_w
            FROM configuracion
            WHERE id = 1
            """
        ).fetchone()
        if fila is None:
            return {"presupuesto_cop": 0, "capacidad_fuente_w": 0}
        return dict(fila)


def guardar_configuracion(presupuesto_cop: int, capacidad_fuente_w: int) -> None:
    """Inserta o actualiza el registro único (id = 1) de configuración del armado."""
    with closing(_conectar()) as conn:
        with conn:
            conn.execute(
                """
                INSERT INTO configuracion (id, presupuesto_cop, capacidad_fuente_w)
                VALUES (1, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    presupuesto_cop = excluded.presupuesto_cop,
                    capacidad_fuente_w = excluded.capacidad_fuente_w
                """,
                (presupuesto_cop, capacidad_fuente_w),
            )


def listar_componentes() -> list[dict]:
    """Retorna todos los componentes registrados ordenados por id ascendente."""
    with closing(_conectar()) as conn:
        filas = conn.execute(
            """
            SELECT id, nombre, categoria, precio_cop, consumo_w
            FROM componentes
            ORDER BY id ASC
            """
        ).fetchall()
        return [dict(fila) for fila in filas]


def obtener_componente(componente_id: int) -> dict | None:
    """Retorna un componente por su id o None si no existe."""
    with closing(_conectar()) as conn:
        fila = conn.execute(
            """
            SELECT id, nombre, categoria, precio_cop, consumo_w
            FROM componentes
            WHERE id = ?
            """,
            (componente_id,),
        ).fetchone()
        if fila is None:
            return None
        return dict(fila)


def agregar_componente(
    nombre: str,
    categoria: str,
    precio_cop: int,
    consumo_w: int,
) -> int:
    """Agrega un nuevo componente y retorna su id autogenerado."""
    with closing(_conectar()) as conn:
        with conn:
            cursor = conn.execute(
                """
                INSERT INTO componentes (nombre, categoria, precio_cop, consumo_w)
                VALUES (?, ?, ?, ?)
                """,
                (nombre, categoria, precio_cop, consumo_w),
            )
            return int(cursor.lastrowid)


def actualizar_componente(
    componente_id: int,
    nombre: str,
    categoria: str,
    precio_cop: int,
    consumo_w: int,
) -> bool:
    """Actualiza un componente existente y retorna True si se modificó alguna fila."""
    with closing(_conectar()) as conn:
        with conn:
            cursor = conn.execute(
                """
                UPDATE componentes
                SET nombre = ?, categoria = ?, precio_cop = ?, consumo_w = ?
                WHERE id = ?
                """,
                (nombre, categoria, precio_cop, consumo_w, componente_id),
            )
            return cursor.rowcount > 0


def eliminar_componente(componente_id: int) -> bool:
    """Elimina un componente por su id y retorna True si existía y fue eliminado."""
    with closing(_conectar()) as conn:
        with conn:
            cursor = conn.execute(
                """
                DELETE FROM componentes
                WHERE id = ?
                """,
                (componente_id,),
            )
            return cursor.rowcount > 0
