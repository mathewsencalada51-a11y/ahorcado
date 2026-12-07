# Ahorcado en Python

Proyecto de Lógica de Programación (UIDE). Juego de consola del ahorcado con 3 niveles de dificultad y puntaje.

## Requisitos
- Python 3.10+ y VS Code

## Ejecutar
```
python src/ahorcado.py
```

## Estructura
- `src/ahorcado.py`: código del juego
- `diagramas/diagrama_flujo.md`: diagrama de flujo (Mermaid)

## Relación código-diagrama
| Bloque del diagrama | Código |
|---|---|
| Elegir nivel / válido | `elegir_nivel()` (bucle while) |
| Mostrar progreso | `mostrar_progreso()` (bucle for) |
| Intentos > 0 / letra válida / está en palabra | `jugar()` (while + if/elif/else) |
| ¿Jugar otra vez? | `main()` (while) |

## Decisiones de diseño y alternativas
Se usó consola en lugar de interfaz gráfica para centrarse en la lógica (condicionales y bucles). Se descartó una lista fija de palabras sin niveles; se agregaron niveles y puntaje como mejora propia.

## Conclusión
Separar el juego en funciones hizo el código más claro y fácil de probar, y el diagrama de flujo sirvió como guía directa para programarlo.
