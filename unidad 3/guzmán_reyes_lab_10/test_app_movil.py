import pytest
from app_movil import (
    PerfilMovil,
    PerfilPro,
    SuscripcionExpiradaError,
    PuntosInsuficientesError
)


@pytest.fixture
def perfil():
    return PerfilMovil("Diego")


def test_atributos_iniciales(perfil):
    assert perfil.username == "Diego"
    assert perfil.gemas == 50
    assert perfil.racha_dias == 1
    assert perfil.notificaciones_activas is True


def test_gemas_negativas():
    with pytest.raises(ValueError):
        PerfilMovil("Diego", -10)


def test_ganar_gemas(perfil):
    assert perfil.ganar_gemas(20) == 70
    assert perfil.gemas == 70


@pytest.mark.parametrize("cantidad", [0, -5, -10])
def test_ganar_gemas_invalidas(perfil, cantidad):
    with pytest.raises(ValueError):
        perfil.ganar_gemas(cantidad)


def test_gastar_gemas(perfil):
    assert perfil.gastar_gemas(20) == 30
    assert perfil.gemas == 30


@pytest.mark.parametrize("cantidad", [0, -1, -20])
def test_gastar_gemas_invalidas(perfil, cantidad):
    with pytest.raises(ValueError):
        perfil.gastar_gemas(cantidad)


def test_puntos_insuficientes(perfil):
    with pytest.raises(PuntosInsuficientesError):
        perfil.gastar_gemas(100)


def test_herencia_perfil_pro():
    usuario = PerfilPro("Diego", 3)

    assert isinstance(usuario, PerfilMovil)
    assert usuario.es_pro is True


def test_suscripcion_invalida():
    with pytest.raises(ValueError):
        PerfilPro("Diego", 0)


def test_descarga_correcta():
    usuario = PerfilPro("Diego", 3)
    assert usuario.descargar_contenido_offline() == "Contenido descargado correctamente."


def test_suscripcion_expirada():
    usuario = PerfilPro("Diego", 1)
    usuario.meses_suscripcion = 0

    with pytest.raises(SuscripcionExpiradaError):
        usuario.descargar_contenido_offline()

    assert usuario.es_pro is False
