# Plan técnico

## Modelo de datos

```mermaid
erDiagram
    CLASE ||--o{ NINO : tiene
    ACTIVIDAD ||--o{ PREGUNTA : contiene
    NINO ||--o{ INTENTO : realiza
    ACTIVIDAD ||--o{ INTENTO : recibe

    CLASE {
        int id PK
        str nombre
        str codigo
    }

    NINO {
        int id PK
        str alias
        str avatar
        int clase_id FK
    }

    ACTIVIDAD {
        int id PK
        str titulo
        str descripcion
        int orden
    }

    PREGUNTA {
        int id PK
        str enunciado
        json opciones
        str respuesta_correcta
        int actividad_id FK
    }

    INTENTO {
        int id PK
        int nino_id FK
        int actividad_id FK
        int aciertos
        int total
        int duracion_segundos
        datetime fecha
    }
```
