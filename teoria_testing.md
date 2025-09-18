# Teoría de Testing y QA con Pytest

## ¿Qué es el Testing de Software?

El **testing** (o pruebas de software) es el proceso de evaluar y verificar que una aplicación de software hace lo que se supone que debe hacer. Su objetivo principal es identificar errores, fallas o defectos en el software antes de que llegue a los usuarios finales.

### ¿Por qué es importante el testing?

1. **Calidad del software**: Garantiza que el código funcione correctamente
2. **Confianza**: Permite hacer cambios sin miedo a romper funcionalidades existentes
3. **Documentación**: Los tests actúan como documentación viva del comportamiento esperado
4. **Ahorro de costos**: Es más barato encontrar y corregir errores temprano
5. **Mantenibilidad**: Facilita el mantenimiento y evolución del código

## Tipos de Testing

### 1. **Unit Testing (Pruebas Unitarias)**
- **¿Qué es?**: Pruebas que verifican el comportamiento de unidades individuales de código (funciones, métodos, clases)
- **Características**:
  - Son rápidas de ejecutar
  - Aisladas (no dependen de otras partes del sistema)
  - Específicas (prueban una sola funcionalidad)
- **Ejemplo**: Probar que la función `suma(2, 3)` retorna `5`

### 2. **Integration Testing (Pruebas de Integración)**
- **¿Qué es?**: Pruebas que verifican que diferentes módulos o servicios funcionen correctamente juntos
- **Ejemplo**: Probar que una función que guarda datos en una base de datos funciona correctamente

### 3. **End-to-End Testing (Pruebas de Extremo a Extremo)**
- **¿Qué es?**: Pruebas que verifican flujos completos de la aplicación desde la perspectiva del usuario
- **Ejemplo**: Probar todo el proceso de registro de un usuario en una aplicación web

## ¿Qué es Pytest?

**Pytest** es un framework de testing para Python que hace que escribir pruebas sea simple y escalable. Es una de las herramientas más populares para testing en Python.

### Características principales de Pytest:

1. **Sintaxis simple**: Usa `assert` nativo de Python
2. **Auto-descubrimiento**: Encuentra automáticamente archivos y funciones de prueba
3. **Fixtures**: Sistema poderoso para configurar datos de prueba
4. **Plugins**: Ecosistema extenso de plugins
5. **Reportes detallados**: Información clara sobre fallos
6. **Parametrización**: Ejecutar la misma prueba con diferentes datos

### ¿Cómo funciona Pytest?

1. **Descubrimiento automático**:
   - Busca archivos que empiecen con `test_` o terminen en `_test.py`
   - Busca funciones que empiecen con `test_`
   - Busca clases que empiecen con `Test`

2. **Ejecución**:
   - Ejecuta cada función de prueba de forma independiente
   - Captura las aserciones (`assert`) y reporta resultados
   - Proporciona información detallada sobre fallos

3. **Reportes**:
   - Muestra qué pruebas pasaron (✓) y cuáles fallaron (✗)
   - Para fallos, muestra exactamente qué se esperaba vs qué se obtuvo

## Conceptos Clave del Testing

### 1. **Assert (Aserción)**
```python
assert suma(2, 3) == 5  # Verifica que el resultado sea 5
```
- **¿Qué es?**: Una declaración que verifica si una condición es verdadera
- **Si es verdadera**: La prueba continúa
- **Si es falsa**: La prueba falla y se reporta el error

### 2. **Test Case (Caso de Prueba)**
```python
def test_suma():
    assert suma(2, 3) == 5    # Caso 1: números positivos
    assert suma(-1, 1) == 0   # Caso 2: números negativos y positivos
    assert suma(0, 0) == 0    # Caso 3: ceros
```
- **¿Qué es?**: Un escenario específico que se prueba
- **Objetivo**: Verificar un comportamiento particular del código

### 3. **Test Suite (Suite de Pruebas)**
- **¿Qué es?**: Una colección de casos de prueba que se ejecutan juntos
- **Ejemplo**: Todos los tests en `test_calculadora.py` forman una suite

### 4. **AAA Pattern (Arrange-Act-Assert)**
```python
def test_suma():
    # Arrange (Preparar): Configurar datos de entrada
    a = 2
    b = 3
    resultado_esperado = 5
    
    # Act (Actuar): Ejecutar la función a probar
    resultado = suma(a, b)
    
    # Assert (Verificar): Comprobar el resultado
    assert resultado == resultado_esperado
```

## Buenas Prácticas de Testing

### 1. **Nombres descriptivos**
```python
# ❌ Malo
def test_suma():
    pass

# ✅ Bueno
def test_suma_dos_numeros_positivos_retorna_resultado_correcto():
    pass
```

### 2. **Una aserción por test (cuando sea posible)**
```python
# ✅ Bueno - cada test verifica una cosa específica
def test_suma_numeros_positivos():
    assert suma(2, 3) == 5

def test_suma_con_cero():
    assert suma(5, 0) == 5

def test_suma_numeros_negativos():
    assert suma(-2, -3) == -5
```

### 3. **Tests independientes**
- Cada test debe poder ejecutarse por sí solo
- No deben depender del orden de ejecución
- No deben compartir estado entre ellos

### 4. **Tests rápidos**
- Los unit tests deben ejecutarse rápidamente
- Evitar operaciones lentas (base de datos, red, archivos)

### 5. **Cobertura de casos edge**
```python
def test_division():
    assert division(10, 2) == 5      # Caso normal
    assert division(0, 5) == 0       # Dividendo cero
    assert division(-10, 2) == -5    # Números negativos
    
    # Caso edge: división por cero
    with pytest.raises(ZeroDivisionError):
        division(10, 0)
```

## Comandos Útiles de Pytest

```bash
# Ejecutar todos los tests
pytest

# Ejecutar con más información
pytest -v

# Ejecutar un archivo específico
pytest test_calculadora.py

# Ejecutar una función específica
pytest test_calculadora.py::test_suma

# Ejecutar tests que contengan una palabra
pytest -k "suma"

# Mostrar print statements
pytest -s

# Parar en el primer fallo
pytest -x

# Mostrar cobertura de código
pytest --cov=calculadora
```

## Ventajas de Usar Pytest

1. **Fácil de aprender**: Sintaxis simple y natural
2. **Potente**: Características avanzadas disponibles cuando las necesites
3. **Flexible**: Se adapta a proyectos pequeños y grandes
4. **Comunidad activa**: Muchos plugins y recursos disponibles
5. **Integración**: Funciona bien con IDEs y herramientas de CI/CD

## Conclusión

El testing es una práctica fundamental en el desarrollo de software que:
- **Mejora la calidad** del código
- **Reduce errores** en producción
- **Facilita el mantenimiento** y evolución del software
- **Aumenta la confianza** para hacer cambios

Pytest hace que implementar estas prácticas sea accesible y eficiente, permitiendo a los desarrolladores escribir código más robusto y confiable.

---

**Recuerda**: Un buen test es como un buen amigo - siempre está ahí cuando lo necesitas y te dice la verdad, aunque no sea lo que quieres escuchar.
