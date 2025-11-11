# Proyecto 3 - Teoría de Computación
## Simulador de Máquinas de Turing

### Autor
Alex

### Descripción
Este proyecto implementa un simulador de Máquinas de Turing de una cinta en Python, cumpliendo con todos los requisitos del Proyecto 3:

1. **Máquina de Turing Reconocedora**: Reconoce el lenguaje L = {a^n b^n | n >= 1}
2. **Máquina de Turing Alteradora**: Invierte (reversa) cadenas binarias

### Características Implementadas

#### ✓ Objetivos Específicos Cumplidos:
- ✅ Parsing de archivos YAML para configuración de MT
- ✅ Parsing de entradas en las cintas
- ✅ Arquitectura de estructuras de datos para configuraciones de MT
- ✅ Visualización de descripciones instantáneas en cada paso
- ✅ Lógica para aceptar/rechazar inputs

#### ✓ Requisitos de MT Reconocedora:
- ✅ 2 cadenas aceptadas con longitud >= 5
- ✅ 2 cadenas rechazadas con longitud >= 5
- ✅ Implementación de una sola cinta

#### ✓ Requisitos de MT Alteradora:
- ✅ 4 cadenas de prueba con longitud >= 5
- ✅ Alteración del input (no solo blancos)

### Estructura del Proyecto

```
Proyecto3_TC/
│
├── turing_machine.py         # Clase principal de la MT
├── yaml_parser.py            # Parser de archivos YAML
├── mt_recognizer.yaml        # Configuración MT Reconocedora
├── mt_alteration.yaml        # Configuración MT Alteradora
├── main.py                   # Programa principal
├── requirements.txt          # Dependencias
└── README.md                 # Este archivo
```

### Instalación

1. Asegúrate de tener Python 3.7 o superior instalado
2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

### Ejecución

Para ejecutar el simulador:
```bash
python main.py
```

El programa mostrará un menú con las siguientes opciones:
1. Ejecutar MT Reconocedora
2. Ejecutar MT Alteradora
3. Ejecutar ambas
4. Salir

### Máquinas de Turing Implementadas

#### 1. MT Reconocedora - L = {a^n b^n | n >= 1}

**Descripción**: Reconoce cadenas que tienen el mismo número de 'a's seguidas del mismo número de 'b's.

**Estados**: [q0, q1, q2, q3, q4, qaccept, qreject]

**Alfabeto de entrada**: {a, b}

**Alfabeto de cinta**: {a, b, X, Y, B}

**Funcionamiento**:
1. Marca la primera 'a' con 'X'
2. Busca la primera 'b' y la marca con 'Y'
3. Regresa al inicio
4. Repite hasta procesar todas las letras
5. Acepta si todas las 'a's tienen su 'b' correspondiente

**Cadenas de prueba**:
- ✓ "aaabbb" (3 a's, 3 b's) - ACEPTADA
- ✓ "aaaabbbb" (4 a's, 4 b's) - ACEPTADA
- ✗ "aabbb" (2 a's, 3 b's) - RECHAZADA
- ✗ "aaabb" (3 a's, 2 b's) - RECHAZADA

#### 2. MT Alteradora - Inversa de Cadena Binaria

**Descripción**: Invierte una cadena de 0's y 1's.

**Estados**: [q0, q1, q2, q3, q4, q5, qaccept]

**Alfabeto de entrada**: {0, 1}

**Alfabeto de cinta**: {0, 1, X, Y, B}

**Funcionamiento**:
1. Marca el primer símbolo de la izquierda
2. Va al final de la cinta
3. Escribe el símbolo al final
4. Regresa al inicio
5. Repite hasta invertir toda la cadena
6. Limpia las marcas

**Cadenas de prueba**:
- "10110" → "01101"
- "11000" → "00011"
- "101010" → "010101"
- "111100" → "001111"

### Formato de Archivos YAML

Los archivos YAML siguen la estructura especificada en el proyecto:

```yaml
mt:
  states: [lista de estados]
  input_alphabet: [símbolos de entrada]
  tape_alphabet: [símbolos de cinta]
  initial_state: estado_inicial
  accept_states: [estados de aceptación]
  blank_symbol: B
  transitions:
    - state: estado_origen
      read: símbolo_leído
      write: símbolo_escrito
      move: dirección (L/R/S)
      next: estado_destino

inputs:
  - "cadena1"
  - "cadena2"
```

### Visualización de Ejecución

El simulador muestra para cada paso:
- Número de paso
- Estado actual
- Contenido de la cinta
- Posición del cabezal (indicada con ^)
- Estado final (aceptado/rechazado)
- Número total de pasos

### Ejemplo de Salida

```
--- Paso 0 ---
Estado: q0
Cinta:  aaabbb
        ^
Posición del cabezal: 0

--- Paso 1 ---
Estado: q1
Cinta:  Xaabbb
         ^
Posición del cabezal: 1
...
```

### Notas Técnicas

- **Una sola cinta**: Ambas máquinas usan una única cinta como se requiere
- **Símbolos auxiliares**: Se usan X, Y para marcar símbolos procesados
- **Blank symbol**: 'B' representa espacios en blanco
- **Prevención de loops**: Máximo 1000 pasos por ejecución
- **Extensión dinámica**: La cinta se extiende automáticamente si es necesario

### Contacto

Para preguntas o comentarios sobre este proyecto, contactar al autor.

---
**Universidad**: [Tu Universidad]
**Curso**: Teoría de Computación
**Semestre**: Sexto Semestre
**Fecha**: Noviembre 2025
