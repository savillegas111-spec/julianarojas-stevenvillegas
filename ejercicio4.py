"""EJERCICIO 4.4: SISTEMA DE DOCENTES Y ASIGNACIONES
------------------------------------------------------------------------------------------------------------------------
CONTEXTO:
La universidad tiene docentes de tiempo completo, tiempo parcial,
invitados y asistentes, cada uno con carga horaria, salario y
responsabilidades diferentes.

REQUERIMIENTOS:
1. Crear clase abstracta "Docente" (ABSTRACCION):
   - Atributos privados: nombre, codigo_docente, especialidad, años_experiencia
   - Atributo protegido: _cursos_asignados (lista)
   - Metodo abstracto: calcular_salario()
   - Metodo abstracto: obtener_carga_maxima()
   - Metodo concreto: asignar_curso(curso)

2. Clases derivadas (HERENCIA):
   - DocenteTiempoCompleto: dedicacion_exclusiva, investigacion, horas_40
   - DocenteTiempoParcial: horas_semana, tarifa_por_hora
   - DocenteInvitado: institucion_origen, periodo_estancia, honorarios
   - Asistente: estudios_posgrado, docente_supervisor, es_practicante

3. ENCAPSULAMIENTO:
   - Salario privado con componentes
   - Metodo privado __calcular_bonificaciones()
   - Evaluacion docente protegida

4. POLIMORFISMO:
   - calcular_salario(): TC (fijo alto), TP (por hora),
     Invitado (honorarios), Asistente (bajo)
   - obtener_carga_maxima(): 4 cursos, 2 cursos, 1 curso, 1 curso

ENTREGABLES:
- Implementar todas las clases
- Crear 2 docentes de cada tipo
- Asignar cursos respetando carga maxima
- Calcular planilla docente usando polimorfismo


"""


from abc import ABC, abstractmethod



#   CLASE ABSTRACTA (ABSTRACCIÓN)

class Docente(ABC):
    # Constructor: atributos encapsulados
    def __init__(self, nombre, codigo_docente, especialidad, años_experiencia):
        self.__nombre = nombre                          # Encapsulamiento (privado)
        self.__codigo_docente = codigo_docente           # Encapsulamiento
        self.__especialidad = especialidad               # Encapsulamiento
        self.__años_experiencia = años_experiencia       # Encapsulamiento
        self._cursos_asignados = []                      # Protegido
        self.__salario_base = 0                          # Encapsulamiento
        self._evaluacion = None                          # Protegido

    # Método para asignar cursos
    def asignar_curso(self, curso):
        if len(self._cursos_asignados) < self.obtener_carga_maxima():
            self._cursos_asignados.append(curso)
        else:
            raise ValueError("Carga máxima de cursos alcanzada")

    # Método privado → Encapsulamiento fuerte
    def __calcular_bonificaciones(self):
        return self.__salario_base * 0.10 if self.__años_experiencia >= 10 else 0

    # Método protegido → usado por las clases hijas
    def _calcular_salario_total(self, salario):
        self.__salario_base = salario
        return salario + self.__calcular_bonificaciones()

    # Métodos abstractos → Fuerzan a las clases hijas a implementarlos (ABSTRACCIÓN)
    @abstractmethod
    def calcular_salario(self):
        pass

    @abstractmethod
    def obtener_carga_maxima(self):
        pass



#   CLASES HIJAS (HERENCIA)


class DocenteTiempoCompleto(Docente):
    def __init__(self, nombre, codigo_docente, especialidad, años_experiencia,
                 dedicacion_exclusiva, investigacion, horas_40):
        super().__init__(nombre, codigo_docente, especialidad, años_experiencia)
        self.dedicacion_exclusiva = dedicacion_exclusiva
        self.investigacion = investigacion
        self.horas_40 = horas_40

    # Polimorfismo: implementación distinta
    def calcular_salario(self):
        salario = 6000 if self.dedicacion_exclusiva else 4500
        salario += 500 if self.investigacion else 0
        return self._calcular_salario_total(salario)

    # Polimorfismo
    def obtener_carga_maxima(self):
        return 4


class DocenteTiempoParcial(Docente):
    def __init__(self, nombre, codigo_docente, especialidad, años_experiencia,
                 horas_semana, tarifa_por_hora):
        super().__init__(nombre, codigo_docente, especialidad, años_experiencia)
        self.horas_semana = horas_semana
        self.tarifa_por_hora = tarifa_por_hora

    def calcular_salario(self):
        salario = self.horas_semana * self.tarifa_por_hora * 4
        return self._calcular_salario_total(salario)

    def obtener_carga_maxima(
