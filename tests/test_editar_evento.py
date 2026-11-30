"""Edición HTTP con base aislada y CSRF real."""
from datetime import datetime, timedelta, timezone
from importlib import import_module
import pytest
from sqlalchemy import select
from tests.test_historial_configuracion import cuenta, enviar
from src.eventos.infraestructura.modelo_evento import EventoModelo
from src.invitaciones.infraestructura.modelo_invitacion import InvitacionModelo


@pytest.fixture
def edicion(cuenta, monkeypatch):
    cliente, fabrica = cuenta
    monkeypatch.setattr(import_module('src.eventos.aplicacion.editar_evento'), 'SessionLocal', fabrica)
    return cliente, fabrica


def datos(**cambios):
    return dict(titulo='Evento editado', descripcion='Nueva descripción', ubicacion='Otro lugar',
                fecha_evento='2099-12-25T18:00:00', fecha_limite_confirmacion='2099-12-20T15:00:00', **cambios)


def test_edicion_actualiza_invitacion_y_conserva_respuesta(edicion):
    cliente, fabrica = edicion
    pagina = cliente.get('/eventos/1/editar')
    assert pagina.status_code == 200
    assert 'name="fecha_evento"' in pagina.text
    assert 'Editar evento' in pagina.text
    assert enviar(cliente, '/eventos/1/editar', datos()).status_code == 303
    invitacion = cliente.get('/eventos/invitacion/invitacion-prueba')
    assert 'Evento editado' in invitacion.text
    assert 'Otro lugar' in invitacion.text
    assert '25/12/2099' in invitacion.text
    with fabrica() as s:
        evento = s.get(EventoModelo, 1)
        assert evento.fecha_evento.hour == 23  # 18 Colombia -> 23 UTC
        inv = s.scalar(select(InvitacionModelo))
        assert (inv.token, inv.estado) == ('invitacion-prueba', 'confirmado')


@pytest.mark.parametrize('campo,valor', [('titulo',''), ('ubicacion',''), ('fecha_evento','2000-01-01T10:00'), ('fecha_evento','no-fecha'), ('fecha_limite_confirmacion','2100-01-01T10:00'), ('fecha_limite_confirmacion','2000-01-01T10:00'), ('fecha_evento','2099-12-25T18:00+02:00')])
def test_edicion_invalida_no_guarda_parcialmente(edicion, campo, valor):
    cliente, fabrica = edicion
    formulario = datos(); formulario[campo] = valor
    respuesta = enviar(cliente, '/eventos/1/editar', formulario)
    assert respuesta.status_code == 400
    assert 'name="fecha_evento"' in respuesta.text
    with fabrica() as s:
        assert s.get(EventoModelo, 1).titulo == 'Celebración 1'


def test_edicion_privada_csrf_y_evento_cerrado(edicion):
    cliente, fabrica = edicion
    assert cliente.get('/eventos/5/editar').status_code == 404
    assert enviar(cliente, '/eventos/5/editar', datos()).status_code == 404
    assert cliente.post('/eventos/1/editar', data=datos()).status_code == 400
    with fabrica() as s:
        s.get(EventoModelo, 1).estado = 'finalizado'; s.commit()
    assert cliente.get('/eventos/1/editar').status_code == 400
    assert enviar(cliente, '/eventos/1/editar', datos()).status_code == 400
    assert '/eventos/1/editar' not in cliente.get('/eventos/1').text
    with cliente.session_transaction() as sesion:
        sesion.clear()
    assert cliente.get('/eventos/2/editar').status_code == 302


def test_ampliar_plazo_vencido_y_conservarlo_sin_cambios(edicion):
    cliente, fabrica = edicion
    vencido = (datetime.now(timezone.utc)-timedelta(days=1)).replace(microsecond=0)
    with fabrica() as s:
        s.get(EventoModelo, 1).fecha_limite_confirmacion = vencido; s.commit()
    assert 'El plazo de confirmación ha finalizado' in cliente.get('/eventos/invitacion/invitacion-prueba').text
    from zoneinfo import ZoneInfo
    formulario = datos()
    formulario['fecha_limite_confirmacion'] = vencido.astimezone(ZoneInfo('America/Bogota')).replace(tzinfo=None).isoformat()
    assert enviar(cliente, '/eventos/1/editar', formulario).status_code == 303
    assert enviar(cliente, '/eventos/1/editar', datos()).status_code == 303
    respuesta = enviar(cliente, '/eventos/invitacion/invitacion-prueba', {'estado':'no_asistire'})
    assert respuesta.status_code in (200,302,303)
    with fabrica() as s:
        assert s.scalar(select(InvitacionModelo)).estado == 'no_asistire'
