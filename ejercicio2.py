"""EJERCICIO 4.2: SISTEMA DE ESTUDIANTES Y MATRICULAS
------------------------------------------------------------------------------------------------------------------------
CONTEXTO:
Gestionar estudiantes de pregrado, posgrado, intercambio y educacion continua,
cada uno con requisitos, costos y beneficios diferentes.

REQUERIMIENTOS:
1. Crear clase abstracta "Estudiante" (ABSTRACCION):
   - Atributos privados: nombre, codigo_estudiante, carrera, semestre_actual
   - Atributo protegido: _cursos_matriculados (lista)
   - Metodo abstracto: calcular_pension()
   - Metodo abstracto: obtener_creditos_maximos()
   - Metodo concreto: matricular_curso(curso)

2. Clases derivadas (HERENCIA):
   - EstudiantePregrado: año_ingreso, promedio_acumulado, beca_porcentaje
   - EstudiantePosgrado: titulo_pregrado, tesis, creditos_maximos_25
   - EstudianteIntercambio: universidad_origen, pais, duracion_estancia
   - EducacionContinua: empresa_patrocinadora, horario_especial

3. ENCAPSULAMIENTO:
   - Promedio privado con acceso controlado
   - Metodo privado __calcular_descuento_beca()
   - Historial academico protegido

4. POLIMORFISMO:
   - calcular_pension(): Pregrado (base), Posgrado (alto),
     Intercambio (convenio), Continua (modular)
   - obtener_creditos_maximos(): 22, 25, 18, 12

ENTREGABLES:
- Implementar todas las clases
- Crear 2 estudiantes de cada tipo
- Simular matricula y calcular pensiones
- Aplicar becas de forma polimórfica


"""


from abc import ABC, abstractmethod


#                       ABSTRACCIÓN

# Clase abstracta que define el modelo común de un estudiante.
# Contiene métodos que deben implementarse en cada tipo de estudiante.
class Estudiante(ABC):

    
    #                    ENCAPSULAMIENTO
    
    # Atributos privados (__): no accesibles desde fuera.
    # Atributos protegidos (_): accesibles en clases hijas.
    def __init__(self, nombre, codigo_estudiante, carrera, semestre_actual):
        self.__nombre = nombre
        self.__codigo_estudiante = codigo_estudiante
        self.__carrera = carrera
        self.__semestre_actual = semestre_actual
        self._cursos_matriculados = []      # protegido
        self._historial_academico = []      # protegido

    # Métodos abstractos → FORMAN PARTE DE LA ABSTRACCIÓN
    @abstractmethod
    def calcular_pension(self):
        pass

    @abstractmethod
    def obtener_creditos_maximos(self):
        pass

    # Método común para todos los estudiantes
    def matricular_curso(self, curso):
        self._cursos_matriculados.append(curso)

    def __str__(self):
        return f"{self.__nombre} ({self.__codigo_estudiante}) - {self.__carrera}"



#                       HERENCIA

# Todas estas clases heredan de Estudiante y reutilizan su estructura.


class EstudiantePregrado(Estudiante):
    def __init__(self, nombre, codigo, carrera, semestre, ano_ingreso, promedio, beca_porcentaje):
        super().__init__(nombre, codigo, carrera, semestre)
        self.__promedio_acumulado = promedio
        self._ano_ingreso = ano_ingreso
        self.__beca_porcentaje = beca_porcentaje

    # ENCAPSULAMIENTO: método privado para calcular beca
    def __calcular_descuento_beca(self, costo):
        return costo * (self.__beca_porcentaje / 100)

    
    #                       POLIMORFISMO
    
    # Redefine el cálculo de pensión según reglas de pregrado
    def calcular_pension(self):
        base = 3500000
        descuento = self.__calcular_descuento_beca(base)
        return base - descuento

    # Cada estudiante define su propio límite de créditos
    def obtener_creditos_maximos(self):
        return 22


class EstudiantePosgrado(Estudiante):
    def __init__(self, nombre, codigo, carrera, semestre, titulo_pregrado, tesis, creditos_maximos_25=True):
        super().__init__(nombre, codigo, carrera, semestre)
        self.__titulo_pregrado = titulo_pregrado
        self.__tesis = tesis
        self._creditos_max = 25 if creditos_maximos_25 else 20

    # POLIMORFISMO: cálculo de pensión distinto al de pregrado
    def calcular_pension(self):
        return 5200000

    def obtener_creditos_maximos(self):
        return self._creditos_max


class EstudianteIntercambio(Estudiante):
    def __init__(self, nombre, codigo, carrera, semestre, universidad, pais, duracion):
        super().__init__(nombre, codigo, carrera, semestre)
        self._universidad_origen = universidad
        self._pais = pais
        self._duracion_estancia = duracion

    # POLIMORFISMO: convenio especial de intercambio
    def calcular_pension(self):
        return 800000

    def obtener_creditos_maximos(self):
        return 18


class EducacionContinua(Estudiante):
    def __init__(self, nombre, codigo, carrera, semestre, empresa, horario):
        super().__init__(nombre, codigo, carrera, semestre)
        self._empresa_patrocinadora = empresa
        self._horario_especial = horario

    # POLIMORFISMO: pensión diferente a las otras modalidades
    def calcular_pension(self):
        return 1200000

    def obtener_creditos_maximos(self):
        return 12




#                   PRUEBA DE FUNCIONAMIENTO


# Crear dos estudiantes por tipo
p1 = EstudiantePregrado("Ana Torres", "P001", "Ingeniería", 3, 2022, 4.5, 30)
p2 = EstudiantePregrado("Luis Pérez", "P002", "Medicina", 5, 2021, 4.0, 10)

g1 = EstudiantePosgrado("María Gómez", "G001", "Maestría Edu", 1, "Lic. Lenguas", True)
g2 = EstudiantePosgrado("Jorge Ríos", "G002", "Doctorado Física", 2, "Físico", False)

i1 = EstudianteIntercambio("Elena Ruiz", "E001", "Arquitectura", 2, "U de Madrid", "España", 6)
i2 = EstudianteIntercambio("Hans Müller", "E002", "Economía", 1, "TU Munich", "Alemania", 12)

c1 = EducacionContinua("Carlos Mora", "C001", "Marketing Digital", 1, "Google", "Nocturno")
c2 = EducacionContinua("Julia Díaz", "C002", "Ciberseguridad", 1, "IBM", "Fines de semana")

# Simular matrícula de cursos
for est in [p1, p2, g1, g2, i1, i2, c1, c2]:
    est.matricular_curso("Curso A")
    est.matricular_curso("Curso B")

# Mostrar pensiones y créditos máximos
estudiantes = [p1, p2, g1, g2, i1, i2, c1, c2]
for est in estudiantes:
    print(est, "-> Pensión:", est.calcular_pension(), "| Créditos máx:", est.obtener_creditos_maximos())
