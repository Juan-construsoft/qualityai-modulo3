"""Tests de la calculadora de descuentos - construido PASO A PASO.

Vamos agregando un test a la vez, entendiendo cada pieza antes de seguir.
Estructura de todo test: Arrange (preparar) - Act (actuar) - Assert (afirmar).

Tests hasta ahora:
  - test_iva_basico                         -> calcular_iva
  - test_descuento_premium_antiguo_nacional -> aplicar_descuento (camino 1 de 7)
"""

from calculadora_descuentos import aplicar_descuento, calcular_iva


def test_iva_basico():
    # Arrange - preparar los datos de entrada
    subtotal = 100000
    # Act - ejecutar la funcion que queremos probar
    resultado = calcular_iva(subtotal)
    # Assert - afirmar que el resultado es el esperado
    assert resultado == 19000.0


def test_descuento_premium_antiguo_nacional():
    # Caso (camino 1 de 7): cliente premium, mas de 5 anos, region nacional -> 25%
    # Arrange
    monto = 1000000
    # Act
    resultado = aplicar_descuento(monto, "premium", 10, "nacional")
    # Assert - 1.000.000 menos 25% = 750.000
    assert resultado == 750000.0
