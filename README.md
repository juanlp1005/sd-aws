# Orquestador de Imágenes Serverless

Proyecto de arquitectura basada en eventos que implementa el patrón **Fan-Out/Fan-In** mediante AWS Step Functions para el procesamiento paralelo de imágenes.

## Estructura del Repositorio

### 1. Código Fuente (`/src`)
Contiene las 4 funciones Lambda que ejecutan la lógica de procesamiento:
- `procesador_thumbnail.py`: Generación de miniatura.
- `procesador_web.py`: Optimización para navegadores web.
- `procesador_mobile.py`: Ajuste de resolución para móviles.
- `procesador_metadata.py`: Extracción de metadatos y consolidación final.

### 2. Infraestructura (`/infra`)
Contiene la definición del flujo de trabajo:
- `step_function_definition.json`: Definición de la máquina de estados en Amazon States Language (ASL).

### 3. Evidencias (`/docs`)
- Documentación gráfica de la ejecución exitosa del pipeline y logs de CloudWatch.

## Configuración de servicios AWS
El flujo sigue una arquitectura desacoplada:
1. **Fan-Out**: Step Functions invoca en paralelo las 3 funciones de procesamiento.
2. **Fan-In**: La función `procesador_metadata` consolida los resultados y genera el reporte final en Amazon S3.