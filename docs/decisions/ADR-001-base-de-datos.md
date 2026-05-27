# ADR-001: Elección de SQLite como base de datos

## Estado

**Aceptado**

## Contexto

La API de gestión de tareas necesita una base de datos relacional para almacenar tareas con sus atributos (identificador, título, descripción, estado y fecha de creación). El proyecto es una aplicación de alcance reducido, diseñada para ejecutarse en un único servidor, con un volumen de datos moderado y sin requisitos de acceso concurrente masivo.

Se requiere una solución que:

- Permita persistir datos de forma fiable entre reinicios del servidor.
- Sea compatible con SQLAlchemy 2.0 como ORM.
- Minimice la complejidad operativa (instalación, configuración, mantenimiento).
- Facilite la ejecución de tests con bases de datos en memoria.
- No añada dependencias externas de infraestructura al entorno de desarrollo.

## Decisión

Se ha elegido **SQLite** como motor de base de datos, almacenando los datos en el archivo local `tareas.db`. La conexión se gestiona a través de SQLAlchemy con el parámetro `check_same_thread=False` para permitir su uso con FastAPI en modo asíncrono con múltiples hilos.

### Razones principales

1. **Cero configuración**: SQLite no requiere instalar ni administrar un servidor de base de datos separado. El motor está integrado en la librería estándar de Python.
2. **Portabilidad**: toda la base de datos reside en un único archivo, lo que simplifica el despliegue, las copias de seguridad y la migración entre entornos.
3. **Aislamiento en tests**: SQLite permite crear bases de datos en memoria (`:memory:`) con `StaticPool`, garantizando tests rápidos y completamente aislados sin afectar los datos de producción.
4. **Compatibilidad total con SQLAlchemy**: SQLite es un dialecto de primera clase en SQLAlchemy 2.0, por lo que todos los modelos ORM y las consultas funcionan sin adaptaciones especiales.
5. **Rendimiento adecuado**: para el volumen de operaciones previsto (CRUD de tareas con concurrencia baja), SQLite ofrece un rendimiento excelente con latencias de lectura y escritura muy bajas.

## Alternativas consideradas

### PostgreSQL

**Ventajas:**

- Soporte completo de transacciones ACID con alta concurrencia.
- Tipos de datos avanzados (JSONB, arrays, rangos).
- Escalabilidad horizontal mediante réplicas de lectura.
- Amplio ecosistema de herramientas de monitorización y administración.
- Idóneo para entornos de producción con múltiples usuarios simultáneos.

**Inconvenientes:**

- Requiere instalar y configurar un servidor de base de datos independiente.
- Añade complejidad operativa: gestión de usuarios, permisos, backups programados y actualizaciones.
- Aumenta los requisitos de infraestructura en desarrollo y CI (se necesita un contenedor o servicio PostgreSQL).
- Sobredimensionado para una aplicación de alcance reducido con un solo servidor y concurrencia baja.

### MySQL

**Ventajas:**

- Motor maduro y ampliamente adoptado en la industria.
- Buen rendimiento en operaciones de lectura intensiva.
- Gran comunidad y abundante documentación.
- Compatibilidad con la mayoría de proveedores de hosting y plataformas cloud.

**Inconvenientes:**

- Requiere un servidor dedicado, al igual que PostgreSQL.
- Menor riqueza de tipos de datos y funcionalidades avanzadas en comparación con PostgreSQL.
- La gestión de conexiones y configuración del servidor añade complejidad innecesaria para este proyecto.
- El manejo de codificación de caracteres (utf8 vs utf8mb4) puede introducir problemas sutiles.
- Sobredimensionado para el caso de uso actual.

## Consecuencias

### Positivas

- **Simplicidad operativa**: no hay que gestionar un servicio de base de datos externo, lo que reduce la carga de mantenimiento y la superficie de errores en despliegue.
- **Desarrollo ágil**: los desarrolladores pueden clonar el repositorio y ejecutar la API inmediatamente sin configurar infraestructura adicional.
- **Tests rápidos y fiables**: el uso de SQLite en memoria permite ejecutar la suite de tests en milisegundos con aislamiento total.
- **Menor coste de infraestructura**: no se necesitan servidores adicionales ni servicios gestionados de base de datos.

### Negativas y riesgos a largo plazo

- **Concurrencia limitada**: SQLite utiliza un bloqueo a nivel de archivo para escrituras. Si el proyecto escala a múltiples instancias del servidor o recibe un volumen alto de escrituras concurrentes, será necesario migrar a PostgreSQL u otro motor cliente-servidor.
- **Sin acceso remoto nativo**: la base de datos reside en el sistema de archivos local, lo que impide que múltiples servicios distribuidos accedan a ella directamente.
- **Funcionalidades SQL reducidas**: algunas características avanzadas (ALTER TABLE completo, procedimientos almacenados, tipos de datos personalizados) no están disponibles en SQLite, lo que podría limitar la evolución del esquema.
- **Migración futura**: si se requiere escalar, será necesario adaptar la configuración de SQLAlchemy (URL de conexión, pool de conexiones) y gestionar la migración de datos al nuevo motor. Gracias al uso del ORM, los cambios en el código de la aplicación serán mínimos.

### Plan de mitigación

Si el proyecto crece en complejidad o número de usuarios, se recomienda migrar a PostgreSQL. El uso de SQLAlchemy como capa de abstracción garantiza que esta transición afecte únicamente a la configuración de conexión en `aplicacion/base_de_datos.py`, manteniendo intactos los modelos, esquemas y lógica de negocio.
