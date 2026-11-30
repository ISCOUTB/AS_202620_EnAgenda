"""Recomendación 1: la lista de invitados se muestra en elementos desplegables."""
from tests.test_historial_configuracion import cuenta  # noqa: F401  (fixture)


def test_lista_de_invitados_usa_elementos_desplegables(cuenta):
    cliente, _ = cuenta
    respuesta = cliente.get('/eventos/1/invitados')
    html = respuesta.text
    assert respuesta.status_code == 200
    assert '<details class="guest-item">' in html
    assert '<summary class="guest-summary">' in html
    assert 'class="guest-row"' not in html
    assert 'Invitada' in html
    assert 'Confirmado' in html


def test_detalle_desplegable_conserva_correo_y_enlace_personal(cuenta):
    cliente, _ = cuenta
    html = cliente.get('/eventos/1/invitados').text
    assert 'class="guest-detail"' in html
    assert 'inv@example.com' in html
    assert '/eventos/invitacion/invitacion-prueba' in html
    assert 'Ver como invitado' in html


def test_evento_sin_invitados_muestra_estado_vacio(cuenta):
    cliente, _ = cuenta
    html = cliente.get('/eventos/2/invitados').text
    assert 'Todavía no hay invitados' in html
    assert '<details class="guest-item">' not in html