# Juego del Ahorcado

Juego del Ahorcado para consola, escrito en Python 3 sin librerías externas. Proyecto de la materia **Lógica de Programación**, construido a partir del diseño previo: análisis del problema, diagrama de flujo y arquitectura en capas.

```
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
Palabra: P _ O G _ A M A
Vidas:   1
Letras usadas: A, E, G, I, M, O, P, U, S, T
```

## Cómo ejecutar

Requiere Python 3.8 o superior.

```bash
python main.py
```

## Reglas

1. El computador elige una palabra al azar y la muestra oculta con guiones bajos.
2. El jugador tiene **6 vidas** e ingresa **una letra por turno**.
3. Si la letra está en la palabra, se revelan **todas** sus posiciones.
4. Si no está, pierde una vida y se dibuja una parte del muñeco (cabeza, cuerpo, brazos y piernas).
5. Gana si descubre la palabra; pierde si las vidas llegan a 0 y se revela la palabra.
6. Al terminar, el juego pregunta si desea jugar otra vez.

### Validaciones

| Situación | Respuesta del sistema |
|---|---|
| Letra en minúscula | Se convierte a mayúscula |
| Entrada vacía, varios caracteres, número o símbolo | Mensaje de error; no pierde vida |
| Letra ya usada | Aviso "Ya usaste esa letra"; no pierde vida |
| Opción de menú inválida | Mensaje de error y vuelve al menú |

## Arquitectura en capas

```
main.py                        Inicio: arranca el controlador
presentacion/
  interfaz_consola.py          Presentación: menú, tablero, mensajes y lectura de entradas
logica/
  controlador.py               Lógica: coordina el menú y el ciclo de turnos
  partida.py                   Lógica: palabra, letras usadas, vidas, victoria y derrota
  validador.py                 Lógica: comprueba que la entrada sea una letra válida y nueva
datos/
  palabras.py                  Datos: lista de palabras y selección aleatoria
  dibujos.py                   Datos: las 7 etapas del ahorcado (0 a 6 errores)
tests/                         Pruebas unitarias (unittest)
```

Solo el controlador se comunica con la interfaz de consola. Por eso la consola podría cambiarse por una interfaz gráfica sin tocar las reglas del juego.

## Diagramas

Los diagramas del diseño están en la carpeta [`diagramas/`](diagramas/), en PNG y SVG. Los archivos editables de draw.io están en [`diagramas/drawio/`](diagramas/drawio/).

### Diagrama de flujo

![Diagrama de flujo](diagramas/01-diagrama-de-flujo.png)

### Arquitectura en capas

![Arquitectura en capas](diagramas/02-arquitectura-capas.png)

### Diagrama de componentes (UML)

![Diagrama de componentes UML](diagramas/03-componentes-uml.png)

## Requisitos cubiertos

| Código | Requisito | Dónde se implementa |
|---|---|---|
| RF01 | Menú principal: Jugar, Ver instrucciones, Salir | `controlador._menu_principal`, `interfaz_consola.mostrar_menu` |
| RF02 | Mostrar instrucciones | `interfaz_consola.mostrar_instrucciones` |
| RF03 | Palabra al azar de una lista interna | `palabras.palabra_aleatoria` |
| RF04 | Mostrar dibujo, palabra oculta, vidas y letras usadas | `interfaz_consola.mostrar_tablero` |
| RF05 | Leer una letra por turno y validarla | `controlador._pedir_letra`, `validador.validar` |
| RF06 | Revelar todas las posiciones de una letra acertada | `Partida.palabra_oculta` |
| RF07 | Descontar una vida por letra incorrecta | `Partida.procesar_letra` |
| RF08 | Declarar victoria o derrota y mostrar la palabra | `controlador._jugar_partida` |
| RF09 | Preguntar si desea jugar otra vez | `controlador._jugar` |
| RF10 | Salir del programa | Opción 3 del menú |
| RNF01 | Python 3 sin librerías externas | Solo usa `random` (biblioteca estándar) |
| RNF02 | Mensajes claros y en español | Todos los textos del juego |
| RNF03 | Ninguna entrada cierra el programa con error | Validaciones + manejo de Ctrl+C |
| RNF04 | Código organizado en módulos por capas | Carpetas `presentacion/`, `logica/`, `datos/` |

## Pruebas

```bash
python -m unittest -v
```
