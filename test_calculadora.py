# =============================================================================
# ARCHIVO DE PRUEBAS (TESTS) - TESTING UNITARIO CON PYTEST
# =============================================================================
# Este archivo contiene las pruebas unitarias para el módulo calculadora.py
# Conceptos clave demostrados:
# 1. Importación de pytest y del módulo a probar
# 2. Funciones de prueba que empiezan con 'test_'
# 3. Uso de assert para verificar resultados esperados
# 4. Múltiples casos de prueba por función
# 5. Cobertura de casos edge (bordes) como ceros y negativos
# =============================================================================

# Importación de pytest: framework de testing para Python
import pytest

# Importación de las funciones que vamos a probar
# Esto crea una dependencia: si calculadora.py cambia, estos tests lo detectarán
from calculadora import suma, resta

# =============================================================================
# TESTS PARA LA FUNCIÓN SUMA
# =============================================================================

def test_suma():
    """
    Prueba unitaria para la función suma().
    
    Este test verifica que la función suma() funcione correctamente
    con diferentes tipos de entrada. Sigue el patrón AAA:
    - Arrange: Los datos están implícitos en cada assert
    - Act: Llamamos a suma() con parámetros específicos
    - Assert: Verificamos que el resultado sea el esperado
    
    Casos probados:
    1. Números positivos
    2. Combinación de positivo y negativo que da cero
    3. Ambos números son cero
    """
    # CASO 1: Números positivos - comportamiento típico
    # Verificamos que 2 + 3 = 5 (caso básico y fundamental)
    assert suma(2, 3) == 5
    
    # CASO 2: Combinación positivo/negativo - caso edge importante
    # Verificamos que -1 + 1 = 0 (prueba el manejo de negativos)
    assert suma(-1, 1) == 0
    
    # CASO 3: Ambos ceros - caso edge (límite)
    # Verificamos que 0 + 0 = 0 (identidad aditiva)
    assert suma(0, 0) == 0

# =============================================================================
# TESTS PARA LA FUNCIÓN RESTA
# =============================================================================

def test_resta():
    """
    Prueba unitaria para la función resta().
    
    Este test verifica que la función resta() funcione correctamente.
    La resta es más compleja que la suma porque NO es conmutativa:
    a - b ≠ b - a (en general)
    
    Casos probados:
    1. Resta normal con resultado positivo
    2. Resta que resulta en número negativo
    3. Resta de números iguales (resultado cero)
    """
    # CASO 1: Resta normal - minuendo mayor que sustraendo
    # Verificamos que 5 - 3 = 2 (caso típico)
    assert resta(5, 3) == 2
    
    # CASO 2: Resta con resultado negativo - caso edge importante
    # Verificamos que 0 - 3 = -3 (cuando el sustraendo es mayor)
    assert resta(0, 3) == -3
    
    # CASO 3: Resta de números iguales - caso edge
    # Verificamos que -1 - (-1) = 0 (cualquier número menos sí mismo es cero)
    assert resta(-1, -1) == 0

# =============================================================================
# NOTAS IMPORTANTES SOBRE ESTOS TESTS:
# =============================================================================
# 
# 1. NOMENCLATURA: Las funciones empiezan con 'test_' para que pytest
#    las encuentre automáticamente
#
# 2. ASSERT: Cada 'assert' es una verificación. Si falla, el test falla
#    y pytest nos muestra exactamente qué se esperaba vs qué se obtuvo
#
# 3. INDEPENDENCIA: Cada test es independiente. Pueden ejecutarse en
#    cualquier orden sin afectarse entre sí
#
# 4. COBERTURA: Estos tests cubren casos normales y casos edge,
#    pero podríamos agregar más (números muy grandes, decimales, etc.)
#
# 5. VELOCIDAD: Son tests rápidos porque no acceden a bases de datos,
#    archivos o red. Solo prueban lógica pura.
# =============================================================================
