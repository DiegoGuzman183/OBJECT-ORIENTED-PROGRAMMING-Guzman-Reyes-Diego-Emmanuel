class SuscripcionExpiradaError(Exception):
    pass


class PuntosInsuficientesError(Exception):
    pass


class PerfilMovil:
    def __init__(self, username, gemas=50):
        if gemas < 0:
            raise ValueError("Las gemas no pueden ser negativas.")

        self.username = username
        self.gemas = gemas
        self.racha_dias = 1
        self.notificaciones_activas = True

    def ganar_gemas(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva.")

        self.gemas += cantidad
        return self.gemas

    def gastar_gemas(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva.")
        if cantidad > self.gemas:
            raise PuntosInsuficientesError(
                f"{self.username} no tiene gemas suficientes.")

        self.gemas -= cantidad
        return self.gemas


class PerfilPro(PerfilMovil):
    def __init__(self, username, meses_suscripcion, gemas=50):
        super().__init__(username, gemas)

        if meses_suscripcion <= 0:
            raise ValueError("La suscripción debe ser mayor a 0 meses.")

        self.meses_suscripcion = meses_suscripcion
        self.es_pro = True

    def descargar_contenido_offline(self):
        if self.meses_suscripcion <= 0:
            self.es_pro = False
            raise SuscripcionExpiradaError("La suscripción ha expirado.")

        return "Contenido descargado correctamente."
