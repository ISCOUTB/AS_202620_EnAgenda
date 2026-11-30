# Registro de Uso de Inteligencia Artificial

## Reglas del equipo

- Todo código generado debe ser revisado.
- Todo código aceptado debe ejecutarse y probarse.
- Las decisiones arquitectónicas pertenecen al equipo.
- No se introducirán datos personales ni credenciales en herramientas externas.
- Se registrarán las propuestas importantes aceptadas, modificadas o rechazadas.

| Fecha | Herramienta | Propósito | Qué se aceptó | Qué se rechazó | Cómo se verificó |
|---|---|---|---|---|---|
| 07-Ago-2026 | Perplexity | Organización inicial del proyecto | Propuesta de estructura para el proyecto | Que existiese un usuario adicional en el proyecto, con el rol de colaborador, el cual se suponía que iba a ser invitado mediante un enlace por el creador/administrador del evento | Por una revisión del equipo, en la cual se consideró el rol de colaborador como innecesario debido a que es un usuario extra que no representa un cambio significativo en el desarrollo del evento, esto sumado al hecho de que la app está pensada para ser intuitiva y que el usuario pueda gestionar sus eventos de manera independiente y sencilla, sin necesidad de terceros para la planeación  |

| Fecha | Herramienta | Propósito | Propuesta o resultado | Qué se aceptó | Qué se rechazó o modificó | Cómo se verificó |
|---|---|---|---|---|---|---|
| 08-Ago-2026 | Perplexity | Definir el mecanismo de invitaciones | Se propuso enviar invitaciones mediante correo electrónico | Se aceptó la necesidad de identificar individualmente a cada invitado | Se rechazó el envío obligatorio por correo debido a la exposición potencial de datos personales en un repositorio público, la necesidad de crear correos ficticios para las pruebas y la posibilidad de que los invitados no revisen o no utilicen el correo electrónico | Revisión de la guía del curso, análisis del carácter público del repositorio y discusión del equipo |
| 08-Ago-2026 | Perplexity | Definir una alternativa al envío por correo | Se propuso generar un enlace individual para cada invitado y compartirlo por un medio externo | Se aceptó el uso de enlaces únicos asociados a cada invitación | Se descartó que todos los invitados utilizaran un único enlace común, porque no permitiría identificar correctamente quién respondió | Análisis del flujo de invitaciones y definición de pruebas para tokens válidos, inválidos y repetidos | 

| Fecha | Herramienta | Propósito | Qué se aceptó | Qué se rechazó | Cómo se verificó |
|---|---|---|---|---|---|
| 15-Ago-2026 | Mermaid | Asistencia en la elaboración del diagrama C4 Context de EnAgenda, utilizando principalmente las guías y documentación proporcionadas por Mermaid. | La estructura y sintaxis recomendada por Mermaid para representar el sistema EnAgenda. | Elementos que no eran necesarios para el C4 Context, como System_Boundary, bases de datos, colas y otros componentes que no correspondían al nivel 1 de un C4. | Se verificó el código mediante el renderizado del diagrama en Mermaid y se comprobó que la estructura correspondiera a un diagrama C4 Context. |


| Fecha | Herramienta | Propósito | Qué se aceptó | Qué se rechazó | Cómo se verificó |
|---|---|---|---|---|---|
| 29/08/2026 | ChatGPT | Revisar el estado del repositorio, organizar Git y Visual Studio Code y definir la estructura del código fuente. | Se aceptó separar la documentación en `docs/` y el código en `src/`, además de organizar el módulo de Invitaciones en `aplicacion/`, `dominio/` e `infraestructura/`. | Se rechazaron estructuras más complejas o distribuidas que no eran necesarias para el alcance de la Semana 4. | Se verificó la estructura mediante comandos de PowerShell y Git, incluyendo `git status` y la inspección de directorios. |
| 29/08/2026 | ChatGPT | Limpiar el repositorio y configurar los archivos necesarios para evitar contenido generado localmente. | Se aceptó eliminar archivos basura y configurar `.gitignore` para excluir archivos generados durante el desarrollo. | Se rechazaron archivos temporales y generados localmente que no debían formar parte del repositorio. | Se verificó mediante `git status` y comandos de comprobación de archivos ignorados. |
| 30/08/2026 | ChatGPT | Implementar el módulo de Invitaciones y hacer funcional la estructura de `src/`. | Se aceptó separar Invitaciones en aplicación, dominio e infraestructura, implementando `GestionarInvitacion`, `Invitacion`, `EstadoInvitacion` y `RepositorioInvitacionesMemoria`. | Se rechazó incorporar una base de datos real en esta etapa y se mantuvo el repositorio en memoria. | Se ejecutó `pytest -q` y se obtuvieron `6 passed`. También se revisaron las rutas y archivos mediante PowerShell. |
| 30/08/2026 | ChatGPT | Crear la interfaz web mínima y conectar el código mediante un primer corte vertical. | Se aceptó utilizar Flask en `app/web.py` como punto de entrada y conectarlo con `GestionarInvitacion`, siguiendo el flujo `Flask → aplicación → dominio → repositorio`. | Se descartó la propuesta anterior basada en Next.js y Server Actions. Tampoco se creó un backend separado ni una API pública. | Se ejecutó `python -u app\web.py` desde la raíz y Flask inició correctamente en `http://127.0.0.1:5000`. |
| 30/08/2026 | ChatGPT | Revisar y alinear la arquitectura documentada con la implementación real del repositorio. | Se aceptó actualizar arc42, el ADR y C4 nivel 2 para reflejar Flask, `src/invitaciones/` y el repositorio en memoria. | Se rechazó documentar como implementados componentes que todavía no existen, como una base de datos, otros servicios independientes o C4 nivel 3. | Se comparó la documentación con la estructura real del repositorio, las pruebas ejecutadas y el arranque de la aplicación |


| Fecha | Herramienta | Propósito | Qué se aceptó | Qué se rechazó | Cómo se verificó |
|---|---|---|---|---|---|
| 13/09/2026 | Mermaid | Asistencia en la elaboración y mejora del diseño del diagrama C4 nivel 3 de EnAgenda, buscando una mejor visibilidad de sus elementos. | Ajustes de diseño orientados a mejorar la visibilidad y legibilidad del diagrama, manteniendo su contenido y estructura. | Cambios en los colores y modificaciones en la organización o distribución de los elementos del diagrama. | Se revisó visualmente el diagrama generado y se verificó que los elementos fueran más visibles y legibles, conservando la estructura y organización original. |

| Fecha | Herramienta | Propósito | Propuesta o resultado | Qué se aceptó | Qué se rechazó o modificó | Cómo se verificó |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 27-Sep-2026 | Perplexity | Organizar cómo se va a desplegar y comprobar el funcionamiento del MVP | Se propuso revisar si era mejor usar Render Free Web Service o el servidor del laboratorio; también se planteó usar Docker para la API Flask, agregar un health check, guardar logs, incluir métricas, configurar CI y dejar documentados los costos y la forma de volver atrás si era necesario. | Se decidió usar Render Free de forma temporal para el MVP, comparar las diferentes opciones para la API Flask y dejar registrada como limitación la suspensión del servicio después de un tiempo sin actividad. | Se decidió no tomar la información guardada en memoria como una solución permanente y tampoco agregar una base de datos temporal solo para realizar esta prueba. | Se comprobará que todo funcione haciendo pruebas locales, construyendo el contenedor Docker, ejecutando el pipeline de GitHub Actions, revisando la URL pública, `/health`, `/metrics` y los logs; además, se hará una prueba después de dejar el servicio 16 minutos sin actividad. |


| Fecha | Herramienta | Propósito | Qué se aceptó | Qué se rechazó | Cómo se verificó |
|---|---|---|---|---|---|
| 04-Oct-2026 | ChatGPT | Apoyar la actualización de la interfaz y del flujo de creación de invitaciones. | Se aceptó implementar un flujo de creación múltiple de invitaciones, permitiendo definir una fecha y hora límite general, indicar la cantidad de invitados y registrar posteriormente el nombre y correo de cada persona. Se incorporaron las vistas HTML y los estilos CSS necesarios para representar el flujo. | Se rechazó mantener la creación directa de una única invitación desde la página principal, crear automáticamente un "Invitado de prueba" y solicitar una fecha límite diferente para cada invitado. También se descartó utilizar únicamente `datetime-local`, optando por controles separados para hora, minutos y período AM/PM. | Se verificó el flujo mediante la ejecución local de la aplicación y las pruebas automatizadas. La suite ejecutada con `python -m pytest -q` obtuvo como resultado `14 passed`. |
| 04-Oct-2026 | ChatGPT | Apoyar la integración de los cambios de la interfaz con los cambios existentes en la rama principal del proyecto. | Se aceptó integrar `feature/ui-invitaciones` con `master`, conservando el nuevo flujo de invitaciones y los cambios existentes relacionados con observabilidad, incluyendo `/health` y `/metrics`. | Se rechazó sobrescribir `master`, forzar el `push` o conservar únicamente una de las versiones de `app/web.py`, ya que esto podía eliminar cambios realizados previamente por otros integrantes. | Se actualizaron las referencias del repositorio, se sincronizó `master`, se integró la rama de interfaz y posteriormente se realizó el `push` a `origin/master`. Las pruebas automatizadas se utilizaron para comprobar que la integración conservara el comportamiento esperado. |
<<<<<<< HEAD
| 04-Oct-2026 | ChatGPT | Apoyar la validación del despliegue de la nueva interfaz y la resolución de errores encontrados durante su ejecución en Dokploy. | Se aceptó reconstruir la aplicación en Dokploy después de integrar los cambios. A partir de los logs del despliegue se identificó la ausencia de `invitados.html`, por lo que se incorporó esta plantilla junto con `invitados.css` para completar el flujo entre la configuración inicial y el registro de los invitados. | Se rechazó modificar la lógica del dominio o `GestionarInvitacion` para solucionar el error, debido a que `TemplateNotFound: invitados.html` correspondía a un recurso faltante de la capa de presentación y no a las reglas del negocio. | Se identificó el error mediante los logs de Dokploy, donde Flask/Jinja2 reportó `TemplateNotFound: invitados.html`. Se comprobó la relación de la ruta con la plantilla requerida y se completaron los archivos necesarios para la interfaz. |

| Fecha | Herramienta | Propósito | Qué se aceptó | Qué se rechazó | Cómo se verificó |
|---|---|---|---|---|---|
| 25-Oct-2026 | ChatGPT | Revisar el repositorio de EnAgenda e interpretar los requisitos de la evidencia S12 y del Taller de Sistemas de Mensajes. | Eliminar el import duplicado de datetime, agrupar abort con los imports de Flask y aclarar el comentario del repositorio en memoria. Planear un prototipo aislado de mensajería como alternativa permitida por el taller. | Eliminar el flujo en memoria sin revisar sus dependencias o considerar las métricas HTTP y el contrato OpenAPI como cumplimiento de los requisitos de mensajería. | Se revisaron el código, las referencias de las pruebas, el contrato OpenAPI y el ADR 0002. Se intentó ejecutar python -m pytest -q, pero la recolección se interrumpió por la dependencia faltante flask_wtf; no se confirmó la aprobación de las pruebas. El prototipo quedó pendiente de implementación. |
=======


| Fecha | Herramienta | Propósito | Qué se aceptó | Qué se rechazó | Cómo se verificó |
|---|---|---|---|---|---|
| 25-Oct-2026 | ChatGPT / Codex | Contrastar la evidencia S12 con el ZIP actual y preparar correcciones de código, pruebas y documentación. | Validación completa antes de guardar el lote heredado; bloqueo del evento y relectura al responder; cabecera no-store en páginas privadas; entorno de pruebas definido antes de importar Flask; pruebas de atomicidad y rollback; arc42 §8, C4 y ADR-0004 sobre PostgreSQL. | Introducir Redis o un broker sin necesidad; afirmar persistencia del flujo heredado; afirmar actualización automática de pantallas, Quality Gate, despliegue o concurrencia PostgreSQL sin verificarlos. | En el entorno de revisión con Python 3.12 se ejecutó python -m pytest -q: 24 passed. Las regresiones transaccionales usan SQLite aislado, con reversión ante un fallo simulado en la segunda inserción. No se ejecutaron Docker, el despliegue ni pruebas multiworker PostgreSQL; deben verificarse en el entorno del equipo. |
>>>>>>> 34097e2 (Completa consistencia de datos y evidencia S12)


| Fecha | Herramienta | Propósito | Qué se aceptó | Qué se rechazó | Cómo se verificó |
|---|---|---|---|---|---|
| 22-Nov-2026 | ChatGPT / Codex | Completar Historial y Configuración de la cuenta. | Cierre manual con conservación de eventos e invitados; filtro de eventos finalizados/cancelados; edición de datos y contraseña con comprobación de clave actual; cuatro colores persistidos por cuenta; migración Alembic aditiva; formularios CSRF y pruebas HTTP. | Eliminar eventos del historial, compartir datos entre usuarios, reabrir eventos cerrados sin una regla definida y guardar contraseñas en texto plano. | python -m pytest -q: 50 passed con Python 3.12 en el entorno de revisión; pruebas con SQLite aislado y CSRF activo, incluyendo migración sobre un usuario existente y reversión. No se ejecutaron Docker ni concurrencia real PostgreSQL; la revisión visual en navegador quedó pendiente por restricciones del entorno. |


| Fecha | Herramienta | Propósito | Qué se aceptó | Qué se rechazó | Cómo se verificó |
|---|---|---|---|---|---|
| 23-Nov-2026 | ChatGPT / Codex | Integrar las paletas completas con el diseño actualizado y completar los módulos operativos por evento. | Azul como predeterminado y alternativas terracota, vino y verde; paletas para barra lateral, tarjetas, formularios y autenticación; agenda con CRUD, zona de Cartagena y validación de cruces; presupuesto con límite, gastos, pagos y Decimal; conservación del CRUD de tareas con cierre de edición al finalizar/cancelar; migración posterior al merge 7d297b6ad7b3. | Sustituir la estructura visual existente; guardar dinero en float; mostrar únicamente un cambio de botón mientras el resto permanece azul; modificar eventos ajenos o cerrados; borrar las tareas e invitaciones existentes. | python -m pytest -q: 83 passed en Python 3.12; pruebas HTTP con CSRF activo y bases SQLite aisladas; upgrade y downgrade de migraciones con datos previos; generación offline de SQL PostgreSQL correcta. No se ejecutó Docker ni concurrencia real PostgreSQL. La revisión visual en navegador debe completarse en el equipo local, porque Chromium no pudo iniciarse en el entorno de revisión. |

## Apoyo en edición de eventos y documentación final

Se utilizó asistencia de IA para proponer e implementar el formulario y caso de
uso de edición, pruebas de autorización y consistencia, actualización de C4 y un
borrador de la reflexión de Jeimy. La reflexión debe ser revisada por su autora.
Las pruebas automatizadas no sustituyen la comprobación visual ni del despliegue.
