# =============================================================================
# MÓDULO CALCULADORA - CÓDIGO A PROBAR
# =============================================================================
# Este módulo contiene funciones básicas de calculadora que serán probadas
# usando pytest. Es un ejemplo perfecto para aprender testing porque:
# 1. Las funciones son simples y fáciles de entender
# 2. Tienen comportamientos predecibles
# 3. Es fácil verificar si los resultados son correctos
# =============================================================================

def suma(a, b):
    """
    Suma dos números y retorna el resultado.
    
    Esta función implementa la operación matemática básica de suma.
    Es una función pura: siempre retorna el mismo resultado para
    los mismos parámetros de entrada y no tiene efectos secundarios.
    
    Args:
        a (int/float): Primer número a sumar
        b (int/float): Segundo número a sumar
    
    Returns:
        int/float: La suma de a + b
    
    Ejemplos:
        >>> suma(2, 3)
        5
        >>> suma(-1, 1)
        0
    """
    # Operación matemática simple: suma de dos números
    # Esta línea es lo que realmente probamos en nuestros tests
    return a + b

def resta(a, b):
    """
    Resta el segundo número del primero y retorna el resultado.
    
    Esta función implementa la operación matemática básica de resta.
    También es una función pura, ideal para testing unitario.
    
    Args:
        a (int/float): Número del cual se resta (minuendo)
        b (int/float): Número que se resta (sustraendo)
    
    Returns:
        int/float: La resta de a - b
    
    Ejemplos:
        >>> resta(5, 3)
        2
        >>> resta(0, 3)
        -3
    """
    # Operación matemática simple: resta de dos números
    # El orden importa: a - b ≠ b - a (excepto cuando a == b)
    return a - b
