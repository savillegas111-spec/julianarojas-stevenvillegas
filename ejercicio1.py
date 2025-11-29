"""CONTEXTO:
Una universidad ofrece diferentes tipos de cursos: teóricos, practicos,
laboratorio y seminarios. Cada tipo tiene metodologia, evaluacion y
creditos diferentes.

REQUERIMIENTOS:
1. Crear clase abstracta "CursoAcademico" (ABSTRACCION):
   - Atributos privados: codigo_curso, nombre, creditos, semestre
   - Atributo protegido: _estudiantes_inscritos (lista)
   - Metodo abstracto: calcular_nota_final()
   - Metodo abstracto: obtener_requisitos()
   - Metodo concreto: inscribir_estudiante(estudiante)

2. Clases derivadas (HERENCIA):
   - CursoTeorico: horas_clase, num_examenes, peso_examenes
   - CursoPractico: horas_practica, proyectos, peso_proyectos
   - CursoLaboratorio: laboratorio_asignado, equipos, peso_practicas
   - Seminario: num_exposiciones, investigacion_requerida, peso_participacion

3. ENCAPSULAMIENTO:
   - Lista de estudiantes privada con limite
   - Metodo privado __validar_prerequisitos()
   - Notas protegidas

4. POLIMORFISMO:
   - calcular_nota_final(): Teorico (60% examenes + 40% tareas),
     Practico (70% proyectos + 30% teoria), Lab (80% practicas + 20% informe),
     Seminario (50% exposicion + 30% investigacion + 20% participacion)

ENTREGABLES:
- Todas las clases implementadas
- Crear 2 cursos de cada tipo
- Inscribir estudiantes y calcular notas
- Mostrar polimorfismo en calculo de notas



"""


from abc import ABC, abstractmethod


#                   ABSTRACCIÓN

# Clase abstracta: define lo esencial de un curso académico
# sin mostrar detalles específicos. Solo define el modelo general.
class CursoAcademico(ABC):


    #                   ENCAPSULAMIENTO

    # Atributos privados (__): NO se pueden acceder directamente.
    # Atributos protegidos (_): uso interno o en clases hijas.
    def __init__(self, codigo_curso, nombre, creditos, semestre):
        self.__codigo_curso = codigo_curso
        self.__nombre = nombre
        self.__creditos = creditos
        self.__semestre = semestre
        self._estudiantes = []   # protegido
        self._notas = {}         # protegido

    def inscribir_estudiante(self, estudiante):
        if estudiante not in self._estudiantes:
            self._estudiantes.append(estudiante)
            print(f"{estudiante} fue inscrito correctamente.")
        else:
            print(f"{estudiante} ya está inscrito en este curso.")

    def registrar_nota(self, estudiante, nota):
        if estudiante in self._estudiantes:
            self._notas[estudiante] = nota
        else:
            print(f"No se puede registrar nota: {estudiante} no está inscrito.")

    def mostrar_informacion(self):
        # Getter seguro que muestra los datos sin exponerlos directamente
        return f"Curso: {self.__nombre} ({self.__codigo_curso}) - Créditos: {self.__creditos}"


    #                   ABSTRACCIÓN (Métodos abstractos)

    # Obligan a que cada curso defina su propio cálculo de nota
    @abstractmethod
    def calcular_nota_final(self, estudiante):
        pass

    @abstractmethod
    def descripcion_metodologia(self):
        pass



#                   HERENCIA

# Todas las clases hijas heredan de CursoAcademico
# y reutilizan su estructura.


class CursoTeorico(CursoAcademico):


    #                   POLIMORFISMO

    # Redefine el método calcular_nota_final según su modelo teórico
    def calcular_nota_final(self, estudiante):
        if estudiante in self._notas:
            examen, tareas = self._notas[estudiante]
            return (examen * 0.7) + (tareas * 0.3)

    def descripcion_metodologia(self):
        return "Curso Teórico: clases magistrales, exámenes y tareas."


class CursoPractico(CursoAcademico):

    # POLIMORFISMO: otra forma distinta de calcular la nota
    def calcular_nota_final(self, estudiante):
        if estudiante in self._notas:
            proyecto, teoria = self._notas[estudiante]
            return (proyecto * 0.6) + (teoria * 0.4)

    def descripcion_metodologia(self):
        return "Curso Práctico: trabajos aplicados y teoría complementaria."


class CursoLaboratorio(CursoAcademico):

    # POLIMORFISMO: cálculo basado en prácticas + informe
    def calcular_nota_final(self, estudiante):
        if estudiante in self._notas:
            practicas, informe = self._notas[estudiante]
            return (practicas * 0.5) + (informe * 0.5)

    def descripcion_metodologia(self):
        return "Laboratorio: prácticas experimentales y reporte final."


class Seminario(CursoAcademico):

    # POLIMORFISMO: seminarios usan tres componentes
    def calcular_nota_final(self, estudiante):
        if estudiante in self._notas:
            exposicion, investigacion, participacion = self._notas[estudiante]
            return (exposicion * 0.4) + (investigacion * 0.4) + (participacion * 0.2)

    def descripcion_metodologia(self):
        return "Seminario: exposición oral, investigación y participación activa."
