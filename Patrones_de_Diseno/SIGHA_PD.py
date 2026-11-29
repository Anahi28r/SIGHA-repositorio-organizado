class ValidadorHorario:
    def __init__(self):
        self.siguiente = None

    def establecer_siguiente(self, validador):
        self.siguiente = validador

    def validar(self, nuevo, horarios, anterior=None):
        if self.siguiente is not None:
            return self.siguiente.validar(
                nuevo, horarios, anterior
            )
        return True


class ValidarDisponibilidad(ValidadorHorario):
    def validar(self, nuevo, horarios, anterior=None):
        if nuevo.dia not in nuevo.docente.disponibilidad:
            print("El docente no está disponible ese día")
            return False
        return super().validar(nuevo, horarios, anterior)


class ValidarCruces(ValidadorHorario):
    def validar(self, nuevo, horarios, anterior=None):
        for horario in horarios:
            if horario is anterior:
                continue

            if nuevo.detectar_conflicto(horario):
                print("Cruce de docente, aula o curso "
                      "con este horario:")
                horario.mostrar()
                return False

        return super().validar(nuevo, horarios, anterior)