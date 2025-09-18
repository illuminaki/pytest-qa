# Introducción a QA y Testing con Pytest

Este es un ejemplo muy sencillo para aprender los conceptos básicos de testing con pytest en Python.

## Estructura del proyecto

```
pytest-qa/
├── calculadora.py          # Código a probar
├── test_calculadora.py     # Archivo de pruebas
└── README.md               # Este archivo
```

## Código a probar (calculadora.py)

```python
def suma(a, b):
    return a + b

def resta(a, b):
    return a - b
```

## Archivo de pruebas (test_calculadora.py)

```python
import pytest
from calculadora import suma, resta

def test_suma():
    assert suma(2, 3) == 5
    assert suma(-1, 1) == 0
    assert suma(0, 0) == 0

def test_resta():
    assert resta(5, 3) == 2
    assert resta(0, 3) == -3
    assert resta(-1, -1) == 0
```

## Cómo ejecutar las pruebas

### Opción 1: Usando entorno virtual (RECOMENDADO)

1. **Crear un entorno virtual**:
   ```bash
   python3 -m venv venv
   ```

2. **Activar el entorno virtual**:
   ```bash
   source venv/bin/activate
   ```

3. **Instalar pytest**:
   ```bash
   pip install pytest
   ```

4. **Ejecutar todas las pruebas**:
   ```bash
   pytest
   ```

5. **Ejecutar con más detalles**:
   ```bash
   pytest -v
   ```

6. **Desactivar el entorno virtual** (cuando termines):
   ```bash
   deactivate
   ```

### Opción 2: Instalación global (si tienes permisos)

1. **Instalar pytest globalmente**:
   ```bash
   pip install pytest
   ```
   
   Si obtienes un error de "externally-managed-environment", usa:
   ```bash
   pip install pytest --break-system-packages
   ```
   
   O instala usando el gestor de paquetes del sistema:
   ```bash
   sudo apt install python3-pytest  # En Ubuntu/Debian
   ```

2. **Ejecutar las pruebas**:
   ```bash
   pytest
   ```

## ¿Qué hace pytest?

- Busca automáticamente archivos que comiencen con `test_` o terminen en `_test.py`
- Ejecuta todas las funciones que comiencen con `test_`
- Muestra si cada prueba pasó (✓) o falló (✗)
- Usa `assert` para verificar que el resultado esperado sea correcto

## Conceptos básicos

- **Test**: Una función que verifica si el código funciona correctamente
- **Assert**: Palabra clave que verifica si una condición es verdadera
- **Test case**: Cada línea `assert` es un caso de prueba específico

¡Eso es todo! Con esto ya tienes una base sólida para empezar con testing en Python.
