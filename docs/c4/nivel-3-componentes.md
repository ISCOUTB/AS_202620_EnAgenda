# C4 — Nivel 3: Componentes de la aplicación web

El límite de este diagrama es el contenedor Flask del nivel 2. Los componentes
agrupan responsabilidades del código; no representan microservicios.

```mermaid
C4Component
    title EnAgenda: componentes internos
    Container_Boundary(web, "Aplicación Flask") {
        Component(http, "Interfaz web y API", "Flask / Jinja2", "Sesión, CSRF, formularios y respuestas")
        Component(cuentas, "Usuarios y cuenta", "Python", "Registro, autenticación, perfil, contraseña y tema")
        Component(eventos, "Eventos e invitaciones", "Python", "Crear, editar, cerrar, agregar invitados y responder")
        Component(modulos, "Tareas, agenda y presupuesto", "Python", "Preparativos, horarios y gastos")
        Component(datos, "Acceso persistente", "SQLAlchemy", "Repositorios, modelos y sesiones")
        Component(legado, "Invitaciones heredadas", "Python", "Dominio, repositorio en memoria y API histórica")
    }
    System_Ext(smtp, "Servidor SMTP", "Entrega externa de correo")
    Rel(http, smtp, "Invoca correo_smtp.py tras guardar invitados", "SMTP / STARTTLS")
    ContainerDb(db, "Base de datos", "PostgreSQL", "Datos persistentes")
    Rel(http, cuentas, "Ejecuta casos de uso")
    Rel(http, eventos, "Ejecuta casos de uso")
    Rel(http, modulos, "Ejecuta casos de uso")
    Rel(http, legado, "Atiende las rutas heredadas")
    Rel(cuentas, datos, "Consulta y actualiza")
    Rel(eventos, datos, "Consulta, bloquea y guarda")
    Rel(modulos, datos, "Consulta, bloquea y guarda")
    Rel(datos, db, "Ejecuta SQL en transacciones")
```

| Componente | Código de referencia | Responsabilidades |
|---|---|---|
| Interfaz web y API | `app/web.py`, `app/modulos_evento.py`, plantillas | Recibe HTTP, exige sesión en áreas privadas y CSRF en formularios, interpreta fechas de Colombia, delega operaciones y renderiza HTML o JSON. Algunas consultas y respuestas persistentes todavía están directamente en `web.py`. |
| Usuarios y cuenta | `src/usuarios/aplicacion` | Valida credenciales y datos de perfil, verifica contraseña actual para cambios sensibles y permite únicamente los temas definidos. |
| Eventos e invitaciones | `src/eventos/aplicacion`, `src/invitaciones/aplicacion` | Controla hasta cuatro eventos activos y treinta invitados por evento. La edición verifica propietario, estado abierto, longitudes y fechas; actualiza en una transacción conservando tokens y respuestas. El cierre conserva datos y bloquea escrituras. |
| Tareas, agenda y presupuesto | `src/tareas`, `src/agenda`, `src/presupuesto` | CRUD de tareas; actividades ordenadas y sin solapamientos; gastos con Decimal, límite, estado de pago y totales. Aplica autorización por evento y bloquea cambios en eventos cerrados. |
| Acceso persistente | Repositorios y modelos en `infraestructura`; `src/compartido/infraestructura/base_datos.py` | Define tablas, claves y restricciones, crea sesiones y realiza consultas. Los casos de uso delimitan las transacciones. Agenda y presupuesto consultan SQLAlchemy directamente; no todos los módulos implementan un repositorio separado. |
| Invitaciones heredadas | Dominio y repositorio en memoria de invitaciones | Conserva el flujo histórico independiente; sus datos son temporales y no se sincronizan con PostgreSQL. |

`src/compartido/aplicacion/acceso_evento.py` centraliza la comprobación de
propietario activo y el bloqueo del evento para escrituras. No es una base de
datos ni un contenedor adicional.

## Ejemplo: editar un evento

1. Flask valida la sesión y CSRF y convierte las fechas del formulario a Colombia.
2. `editar_evento` obtiene y bloquea el evento del propietario activo.
3. Valida estado y fechas antes de modificar título, descripción, ubicación y plazos.
4. La transacción guarda todo o revierte ante un error.
5. Las invitaciones persistentes consultan el mismo evento y muestran sus nuevos
   datos, manteniendo token y respuesta. No se notifican cambios automáticamente.

El plazo de respuesta es común para todas las invitaciones del evento. Ampliarlo
puede volver a habilitar respuestas. Los horarios de agenda no se desplazan
automáticamente y la edición no reinicia las confirmaciones existentes.

El adaptador `src/invitaciones/infraestructura/correo_smtp.py` intenta enviar
correos tras guardar invitados y devuelve cantidades aceptadas y fallidas. El
fallo de SMTP no borra las invitaciones guardadas. La edición no llama a SMTP.
