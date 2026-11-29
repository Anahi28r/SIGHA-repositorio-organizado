class Persona:
    def __init__(self, nombre, identificacion):
        self.nombre = nombre
        self.identificacion = identificacion

    def mostrar(self):
        print(self.nombre)

class Docente(Persona):
    status = "Activo"

    def __init__(self, nombre, identificacion, disponibilidad):
        super().__init__(nombre, identificacion)
        self.disponibilidad = disponibilidad  

    def mostrar(self):
        print("Docente:", self.nombre)

    def consultar_horarios(self, sistema):
        horarios = []
        for horario in sistema.horarios:
            if horario.docente.identificacion == self.identificacion:
                horarios.append(horario)
        return horarios

    @classmethod
    def ver_estado(cls):
        print(cls.status)

    @staticmethod
    def mensaje():
        print("Docente registrado")


class Estudiante(Persona):
    estado = "Activo"

    def __init__(self, nombre, identificacion, correo, curso):
        super().__init__(nombre, identificacion)
        self.correo = correo
        self.curso = curso

    def mostrar(self):
        print("Estudiante:", self.nombre)

    def consultar_horarios(self, sistema):
        horarios = []
        for horario in sistema.horarios:
            if horario.curso.codigo == self.curso.codigo:
                horarios.append(horario)
        return horarios

    @classmethod
    def ver_estado(cls):
        print(cls.estado)

    @staticmethod
    def mensaje():
        print("Estudiante registrado")

class Asignatura:
    def __init__(self, nombre, codigo, horas):
        self.nombre = nombre
        self.codigo = codigo
        self.horas = horas

    def mostrar(self):
        print(self.nombre)


class Aula:
    def __init__(self, numero, capacidad, tipo):
        self.numero = numero
        self.capacidad = capacidad
        self.tipo = tipo

    def mostrar(self):
        print("Aula:", self.numero)


class Curso:
    def __init__(self, nombre, paralelo, semestre, codigo):
        self.nombre = nombre
        self.paralelo = paralelo
        self.semestre = semestre
        self.codigo = codigo

    def mostrar(self):
        print(self.codigo, "-", self.nombre, self.paralelo)


class Periodo:
    def __init__(self, numero, inicio, fin):
        self.numero = numero
        self.inicio = self.convertir_hora(inicio)
        self.fin = self.convertir_hora(fin)
        if self.inicio >= self.fin:
            raise ValueError("La hora inicial debe ser menor que la final")

    @staticmethod
    def convertir_hora(texto):
        partes = texto.split(":")
        if len(partes) != 2:
            raise ValueError("Utilice el formato HH:MM")
        horas = int(partes[0])
        minutos = int(partes[1])
        if horas < 0 or horas > 23 or minutos < 0 or minutos > 59:
            raise ValueError("Hora incorrecta")
        return horas * 60 + minutos

    @staticmethod
    def mostrar_hora(minutos):
        return f"{minutos // 60:02d}:{minutos % 60:02d}"

    def se_superpone_con(self, otro):
        return self.inicio < otro.fin and otro.inicio < self.fin

    def mostrar(self):
        print("Periodo", self.numero,
              self.mostrar_hora(self.inicio), "-", self.mostrar_hora(self.fin))


class Horario:
    def __init__(self, dia, periodo, docente, asignatura, aula, curso):
        self.dia = dia
        self.periodo = periodo
        self.docente = docente
        self.asignatura = asignatura
        self.aula = aula
        self.curso = curso

    def mostrar(self):
        print(self.dia, "|", Periodo.mostrar_hora(self.periodo.inicio),
              "-", Periodo.mostrar_hora(self.periodo.fin),
              "|", self.asignatura.nombre, "| Docente:", self.docente.nombre,
              "| Aula:", self.aula.numero, "| Curso:", self.curso.codigo)

    def detectar_conflicto(self, otro):
        if self.dia != otro.dia:
            return False
        if not self.periodo.se_superpone_con(otro.periodo):
            return False
        if self.docente.identificacion == otro.docente.identificacion:
            return True
        if self.aula.numero == otro.aula.numero:
            return True
        if self.curso.codigo == otro.curso.codigo:
            return True
        return False

class SIGHA:
    def __init__(self):
        self.docentes = []
        self.estudiantes = []
        self.asignaturas = []
        self.aulas = []
        self.cursos = []
        self.periodos = []
        self.horarios = []

    def validar_horario(self, nuevo, anterior=None):
        if nuevo.dia not in nuevo.docente.disponibilidad:
            print("El docente no está disponible ese día")
            return False
        for horario in self.horarios:
            if horario is anterior:
                continue  
            if nuevo.detectar_conflicto(horario):
                print("Cruce de docente, aula o curso con este horario:")
                horario.mostrar()
                return False
        return True

    def agregar_horario(self, horario):
        if self.validar_horario(horario):
            self.horarios.append(horario)
            print("Horario registrado")
            return True
        return False

    def modificar_horario(self, anterior, nuevo):
        if anterior not in self.horarios:
            print("Horario no encontrado")
            return False
        if self.validar_horario(nuevo, anterior):
            posicion = self.horarios.index(anterior)
            self.horarios[posicion] = nuevo
            print("Horario modificado")
            return True
        print("Se conserva el horario anterior")
        return False

    def mostrar_horarios(self, horarios):
        if not horarios:
            print("No hay horarios para esta consulta")
        for horario in horarios:
            horario.mostrar()

def crear_ejemplo():
    sistema = SIGHA()
    curso1 = Curso("TI", "A", 2, "TI2A")
    curso2 = Curso("TI", "B", 2, "TI2B")
    docente1 = Docente("Carlos", "D01", ["Lunes", "Miércoles", "Viernes"])
    docente2 = Docente("Ana", "D02", ["Lunes", "Martes", "Jueves"])
    estudiante1 = Estudiante("Luis", "E01", "luis@example.com", curso1)
    estudiante2 = Estudiante("María", "E02", "maria@example.com", curso2)
    asignatura1 = Asignatura("POO", "POO01", 4)
    asignatura2 = Asignatura("Base de Datos", "BD01", 4)
    aula1 = Aula("101", 30, "Laboratorio")
    aula2 = Aula("102", 35, "General")
    periodo1 = Periodo(1, "07:00", "09:00")
    periodo2 = Periodo(2, "09:00", "11:00")

    sistema.docentes = [docente1, docente2]
    sistema.estudiantes = [estudiante1, estudiante2]
    sistema.cursos = [curso1, curso2]
    sistema.asignaturas = [asignatura1, asignatura2]
    sistema.aulas = [aula1, aula2]
    sistema.periodos = [periodo1, periodo2]
    sistema.agregar_horario(Horario("Lunes", periodo1, docente1,
                                   asignatura1, aula1, curso1))
    sistema.agregar_horario(Horario("Lunes", periodo2, docente2,
                                   asignatura2, aula2, curso2))
    return sistema

def demostrar_polimorfismo(sistema):
    personas = sistema.docentes + sistema.estudiantes
    for persona in personas:
        persona.mostrar()
        horarios = persona.consultar_horarios(sistema)
        sistema.mostrar_horarios(horarios)
        print()


def seleccionar(lista):
    if not lista:
        raise ValueError("No hay elementos disponibles")
    for numero, objeto in enumerate(lista, 1):
        print(numero, end=". ")
        objeto.mostrar()
    numero = int(input("Seleccione un número: "))
    if numero < 1 or numero > len(lista):
        raise ValueError("Selección incorrecta")
    return lista[numero - 1]


def seleccionar_dia():
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    for numero, dia in enumerate(dias, 1):
        print(numero, dia)
    numero = int(input("Día: "))
    if numero < 1 or numero > 5:
        raise ValueError("Día incorrecto")
    return dias[numero - 1]


def menu(sistema):
    while True:
        print("\nSIGHA")
        print("1. Ver todos los horarios")
        print("2. Consultar por docente o estudiante")
        print("3. Crear horario")
        print("4. Modificar día y período")
        print("5. Demostrar polimorfismo")
        print("6. Consultar por curso o aula")
        print("0. Salir")
        try:
            opcion = input("Opción: ").strip()
            if opcion == "0":
                break
            elif opcion == "1":
                sistema.mostrar_horarios(sistema.horarios)
            elif opcion == "2":
                tipo = input("1. Docente / 2. Estudiante: ").strip()
                if tipo == "1":
                    persona = seleccionar(sistema.docentes)
                elif tipo == "2":
                    persona = seleccionar(sistema.estudiantes)
                else:
                    raise ValueError("Tipo incorrecto")
                sistema.mostrar_horarios(persona.consultar_horarios(sistema))
            elif opcion == "3":
                print("Docente:")
                docente = seleccionar(sistema.docentes)
                print("Asignatura:")
                asignatura = seleccionar(sistema.asignaturas)
                print("Aula:")
                aula = seleccionar(sistema.aulas)
                print("Curso:")
                curso = seleccionar(sistema.cursos)
                print("Período:")
                periodo = seleccionar(sistema.periodos)
                dia = seleccionar_dia()
                sistema.agregar_horario(Horario(dia, periodo, docente,
                                               asignatura, aula, curso))
            elif opcion == "4":
                anterior = seleccionar(sistema.horarios)
                dia = seleccionar_dia()
                periodo = seleccionar(sistema.periodos)
                nuevo = Horario(dia, periodo, anterior.docente,
                                anterior.asignatura, anterior.aula, anterior.curso)
                sistema.modificar_horario(anterior, nuevo)
            elif opcion == "5":
                demostrar_polimorfismo(sistema)
            elif opcion == "6":
                tipo = input("1. Curso / 2. Aula: ").strip()
                horarios = []
                if tipo == "1":
                    curso = seleccionar(sistema.cursos)
                    for horario in sistema.horarios:
                        if horario.curso.codigo == curso.codigo:
                            horarios.append(horario)
                elif tipo == "2":
                    aula = seleccionar(sistema.aulas)
                    for horario in sistema.horarios:
                        if horario.aula.numero == aula.numero:
                            horarios.append(horario)
                else:
                    raise ValueError("Tipo incorrecto")
                sistema.mostrar_horarios(horarios)
            else:
                print("Opción incorrecta")
        except ValueError as error:
            print("No se realizó la operación:", error)
        except (EOFError, KeyboardInterrupt):
            break
    print("Fin de SIGHA")


if __name__ == "__main__":
    sistema = crear_ejemplo()
    menu(sistema)