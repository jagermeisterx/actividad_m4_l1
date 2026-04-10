"""
¿Qué es la programación orientada a objetos?
    Es un paradigma de programación que organiza el código usando "objetos",
    que son estructuras que combinan atributos y funciones (métodos)
    en una sola unidad. La idea es representar cosas del mundo real
    dentro del programa, haciendo que el código sea más ordenado y reutilizable.

¿En qué se diferencia de la programación estructurada?
    En la programación estructurada el código se organiza en funciones y
    secuencias de instrucciones que van paso a paso, los datos y las funciones
    están separados. En cambio, en la orientada a objetos los datos y las funciones se agrupan
    dentro de objetos, lo que permite encapsular la lógica y reutilizar código.

Ejemplo de la vida cotidiana donde se ve el concepto de objeto:
    Un auto es un buen ejemplo. Todos los autos tienen atributos como marca,
    color, modelo y patente. También tienen comportamientos como acelerar,
    frenar y encender. La "clase" sería el concepto general de Auto, y cada
    auto específico (por ejemplo mi auto rojo marca Toyota) sería un objeto.
"""


# DEFINICIÓN DE UNA CLASE

class Perro:
    def __init__(self, nombre, edad, raza):
        self.nombre = nombre
        self.edad = edad
        self.raza = raza

    def ladrar(self):
        print("¡Guau!")

mi_perro = Perro("Chaucha", 3, "Labrador")
print(f"Mi perro se llama {mi_perro.nombre}, tiene {mi_perro.edad} años y es de raza {mi_perro.raza}")
mi_perro.ladrar()

""" 
DIFERENCIAR CONCEPTOS
 Clase, instancia y objeto:
 - Clase: es como un molde o plantilla que define qué atributos y métodos
   va a tener algo. Por ejemplo, la clase Perro define que todo perro
   tiene nombre, edad y raza.
 - Objeto: es algo concreto creado a partir de esa clase. "Toby" es un objeto.
 - Instancia: es básicamente lo mismo que objeto. Cuando decimos que "Toby"
   es una instancia de Perro, queremos decir que fue creado usando esa clase.
 Atributo y estado:
 - Atributo: es una característica o propiedad que tiene un objeto.
   Por ejemplo, "nombre", "edad" y "raza" son atributos de Perro.
 - Estado: es el conjunto de valores que tienen los atributos en un momento
   dado. Si mi_perro tiene nombre="Toby", edad=3, raza="Labrador",
   ese es su estado actual. Si le cambio la edad a 4, su estado cambia.

 Método y comportamiento:
 - Método: es una función definida dentro de una clase. Por ejemplo,
   ladrar() es un método de la clase Perro.
 - Comportamiento: es lo que el objeto puede hacer, es decir, las acciones
   que realiza a través de sus métodos. El comportamiento de un perro
   incluye ladrar. El método es el código, el comportamiento es la acción.

 PRINCIPIOS DE POO

 Abstracción:
 La abstracción consiste en mostrar solo lo esencial y ocultar los detalles
 internos que no son necesarios para el usuario. En este ejemplo, cuando
 alguien usa la clase PerroEncapsulado, solo necesita saber que puede crear
 un perro con nombre, edad y raza, y que puede llamar a mostrar_info() o
 ladrar(). No necesita saber cómo están guardados los datos internamente.
 Es como cuando usamos un control remoto: apretamos un botón y funciona,
 sin necesidad de saber qué pasa adentro.
"""

class PerroEncapsulado:
    def __init__(self, nombre, edad, raza):
        self._nombre = nombre
        self._edad = edad
        self._raza = raza

    def ladrar(self):
        print("¡Guau!")

    def mostrar_info(self):
        return f"Nombre: {self._nombre}, \nEdad: {self._edad} años, \nRaza: {self._raza}"


mi_perro_2 = PerroEncapsulado("Mr. Peanutbutter", 5, "Golden Retriever")
print(mi_perro_2.mostrar_info())
mi_perro_2.ladrar()
