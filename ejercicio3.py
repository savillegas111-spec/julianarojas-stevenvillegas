"""EJERCICIO 4.3: SISTEMA DE EVALUACIONES Y CALIFICACIONES
------------------------------------------------------------------------------------------------------------------------
CONTEXTO:
La universidad usa diferentes tipos de evaluaciones: examenes escritos,
practicas calificadas, proyectos grupales y exposiciones, cada uno con
rubrica y peso diferente.

REQUERIMIENTOS:
1. Crear clase abstracta "Evaluacion" (ABSTRACCION):
   - Atributos privados: codigo_eval, curso, fecha, peso_porcentaje
   - Atributo protegido: _calificaciones (diccionario estudiante:nota)
   - Metodo abstracto: calcular_nota_estudiante()
   - Metodo abstracto: generar_estadisticas()

2. Clases derivadas (HERENCIA):
   - ExamenEscrito: num_preguntas, tiempo_minutos, tipo (multiple, desarrollo)
   - PracticaCalificada: ejercicios, tiempo_minutos, puede_consultar_material
   - ProyectoGrupal: num_integrantes, etapas, peso_por_etapa
   - Exposicion: duracion_minutos, rubrica_evaluacion, preguntas_respuestas

3. ENCAPSULAMIENTO:
   - Calificaciones privadas
   - Metodo privado __aplicar_curva()
   - Validacion de notas (0-20)

4. POLIMORFISMO:
   - calcular_nota_estudiante() considera diferentes criterios
   - generar_estadisticas(): promedio, mediana, aprobados, desaprobados

ENTREGABLES:
- Todas las clases implementadas
- Crear evaluaciones de cada tipo
- Ingresar calificaciones de varios estudiantes
- Generar estadisticas de forma polimórfica


"""



from abc import ABC, abstractmethod
import statistics


#                          ABSTRACCIÓN

# Clase abstracta que representa cualquier tipo de evaluación.
# Define la estructura común y obliga a las clases hijas
# a implementar ciertos comportamientos.
class Evaluacion(ABC):

    
    #                     ENCAPSULAMIENTO
    
    # Uso de atributos privados (__) y protegidos (_)
    def __init__(self, codigo_eval, curso, fecha, peso_porcentaje):
        self.__codigo_eval = codigo_eval
        self.__curso = curso
        self.__fecha = fecha
        self.__peso_porcentaje = peso_porcentaje
        self._calificaciones = {}   # protegido → accesible en clases hijas

    # Método accesible para registrar notas
    def agregar_calificacion(self, estudiante, nota):
        if 0 <= nota <= 20:
            self._calificaciones[estudiante] = nota
        else:
            raise ValueError("La nota debe estar entre 0 y 20")

    # Método privado → solo accesible dentro de esta clase
    def __aplicar_curva(self, nota):
        nota_final = nota * 1.05
        return min(nota_final, 20)

    # Método para recuperar la nota final aplicando la curva
    def obtener_nota_final(self, estudiante):
        if estudiante in self._calificaciones:
            nota = self._calificaciones[estudiante]
            return self.__aplicar_curva(nota)
        raise KeyError("Estudiante no encontrado")

    # Métodos abstractos → las clases hijas DEBEN implementarlos
    @abstractmethod
    def calcular_nota_estudiante(self, estudiante):
        pass

    @abstractmethod
    def generar_estadisticas(self):
        pass



#                          HERENCIA

# Todas estas clases derivan de Evaluacion y utilizan su
# estructura base.


class ExamenEscrito(Evaluacion):
    def __init__(self, codigo_eval, curso, fecha, peso_porcentaje, num_preguntas, tiempo_minutos, tipo):
        super().__init__(codigo_eval, curso, fecha, peso_porcentaje)
        self.num_preguntas = num_preguntas
        self.tiempo_minutos = tiempo_minutos
        self.tipo = tipo

    
    #                         POLIMORFISMO
    
    # Sobrescribe el cálculo de la nota según el tipo de examen
    def calcular_nota_estudiante(self, estudiante):
        nota = self.obtener_nota_final(estudiante)
        if self.tipo == "multiple":
            return nota * 1.02 if nota <= 18 else 20
        return nota

    # Estadísticas específicas del examen escrito
    def generar_estadisticas(self):
        notas = [self.calcular_nota_estudiante(e) for e in self._calificaciones]
        return {
            "promedio": statistics.mean(notas),
            "mediana": statistics.median(notas),
