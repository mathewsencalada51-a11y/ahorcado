# Diagrama de flujo - Ahorcado

```mermaid
flowchart TD
    A([Inicio]) --> B[Elegir nivel]
    B --> C{¿Nivel válido?}
    C -- No --> B
    C -- Sí --> D[Elegir palabra e intentos]
    D --> E{¿Intentos > 0?}
    E -- No --> L[Mostrar: perdiste]
    E -- Sí --> F[Mostrar progreso]
    F --> G{¿Palabra completa?}
    G -- Sí --> W[Mostrar: ganaste]
    G -- No --> H[/Leer letra/]
    H --> I{¿Letra válida y nueva?}
    I -- No --> E
    I -- Sí --> J{¿Está en la palabra?}
    J -- Sí --> K[Agregar a adivinadas] --> E
    J -- No --> M[Restar intento] --> E
    L --> N{¿Jugar otra vez?}
    W --> N
    N -- Sí --> B
    N -- No --> Z([Fin])
```
