"""Edición atómica de un evento propio; las invitaciones consultan sus fechas."""
from datetime import datetime, timezone
from src.compartido.infraestructura.base_datos import SessionLocal
from src.compartido.aplicacion.acceso_evento import obtener_evento, texto


def editar_evento(usuario_id, evento_id, titulo, descripcion, ubicacion,
                  fecha_evento, fecha_limite_confirmacion):
    titulo = texto(titulo, "Título", 150)
    descripcion = texto(descripcion, "Descripción", 2000, False)
    ubicacion = texto(ubicacion, "Ubicación", 255)
    if any(f.tzinfo is None or f.utcoffset() is None
           for f in (fecha_evento, fecha_limite_confirmacion)):
        raise ValueError("Las fechas deben incluir una zona horaria.")
    with SessionLocal() as sesion, sesion.begin():
        evento = obtener_evento(sesion, evento_id, usuario_id, escritura=True)
        ahora = datetime.now(timezone.utc)
        if fecha_evento <= ahora:
            raise ValueError("La fecha del evento debe ser futura.")
        if fecha_limite_confirmacion >= fecha_evento:
            raise ValueError("El límite de confirmación debe ser anterior al evento.")
        anterior = evento.fecha_limite_confirmacion
        if anterior.tzinfo is None:
            anterior = anterior.replace(tzinfo=timezone.utc)
        # Un plazo ya vencido puede conservarse al corregir otros datos.
        if fecha_limite_confirmacion <= ahora and fecha_limite_confirmacion != anterior:
            raise ValueError("El nuevo límite de confirmación debe ser futuro.")
        evento.titulo = titulo
        evento.descripcion = descripcion or None
        evento.ubicacion = ubicacion
        evento.fecha_evento = fecha_evento.astimezone(timezone.utc)
        evento.fecha_limite_confirmacion = fecha_limite_confirmacion.astimezone(timezone.utc)
        # No se recrean invitaciones ni se borran respuestas o actividades.
