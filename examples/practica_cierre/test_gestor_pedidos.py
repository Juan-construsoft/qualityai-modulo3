"""Tests para gestor_pedidos — DELIBERADAMENTE incompletos.

Cobertura de tests entre 60% y 75%: las estudiantes deben identificar
las ramas no cubiertas con pytest-cov.
"""

import pytest
from gestor_pedidos import validar_pedido, estado_pedido, calcular_envio


# --- validar_pedido: cobertura completa ---

def test_validar_pedido_ok():
    pedido = {"items": ["zapatos"], "cliente": "Juan"}
    assert validar_pedido(pedido) is True


def test_validar_pedido_no_es_dict():
    assert validar_pedido("no soy un dict") is False


def test_validar_pedido_sin_items():
    pedido = {"items": [], "cliente": "Juan"}
    assert validar_pedido(pedido) is False


def test_validar_pedido_sin_cliente():
    pedido = {"items": ["zapatos"]}
    assert validar_pedido(pedido) is False


# --- estado_pedido: solo 3 de 9 ramas cubiertas (gap deliberado) ---

def test_estado_pedido_pendiente():
    assert estado_pedido("P") == "Pendiente"


def test_estado_pedido_entregado():
    assert estado_pedido("D") == "Entregado"


def test_estado_pedido_desconocido():
    assert estado_pedido("Z") == "Desconocido"


# --- calcular_envio: solo 3 de 8+ ramas cubiertas (gap mayor) ---

def test_calcular_envio_nacional_no_urgente():
    assert calcular_envio(2, "nacional", urgente=False, cliente_premium=False) == 15000


def test_calcular_envio_internacional_urgente():
    assert calcular_envio(3, "internacional", urgente=True, cliente_premium=False) == 80000


def test_calcular_envio_premium_descuento():
    # Premium nacional no urgente, peso bajo: 15000 * 0.85 = 12750
    assert calcular_envio(2, "nacional", urgente=False, cliente_premium=True) == 12750
