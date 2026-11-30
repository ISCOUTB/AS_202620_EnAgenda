# C4 — Nivel 2: Contenedores

```mermaid
C4Container
    title EnAgenda: contenedores
    Person(org, "Organizador", "Cuenta autenticada")
    Person(inv, "Invitado", "Enlace con token")
    System_Boundary(s, "EnAgenda") {
        Container(web, "Aplicación web", "Python / Flask / Gunicorn / Jinja2", "Interfaz HTML, API heredada y lógica del monolito modular")
        ContainerDb(db, "Base de datos", "PostgreSQL", "Usuarios, eventos, invitaciones, tareas, actividades, límites de presupuesto y gastos")
    }
    System_Ext(smtp, "Servidor SMTP", "Servicio de correo externo")
    Rel(web, smtp, "Envía enlaces al agregar invitados", "SMTP / STARTTLS")
    Rel(org, web, "Administra sus eventos y preferencias", "HTTP / HTML")
    Rel(inv, web, "Consulta y responde su invitación", "HTTP / HTML")
    Rel(web, db, "Consulta y modifica mediante transacciones", "SQLAlchemy / psycopg / SQL")
```

Flask renderiza la interfaz en el servidor. Los módulos Python y SQLAlchemy son
partes de la aplicación, no servicios independientes. Docker Compose define los
servicios `enagenda` y `db`; PostgreSQL conserva sus datos en un volumen.
Alembic versiona el esquema y debe ejecutarse también en cada base desplegada.
Dokploy administra el despliegue; el protocolo externo y TLS dependen de su
configuración, por lo que el diagrama no afirma que HTTPS esté verificado.

Las rutas heredadas `/invitacion/<token>` y `/api/v1/invitaciones/<token>` usan
un almacén en memoria por proceso; no comparten los datos del flujo persistente
`/eventos/invitacion/<token>`. Las métricas también viven en memoria. No hay
broker ni caché de negocio desplegados.
