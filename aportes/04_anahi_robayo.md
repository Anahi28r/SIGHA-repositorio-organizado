# Propuestas de Anahi Carolina Robayo Tuarez

[Volver a la presentación de SIGHA](../README.md)

Mis propuestas relacionan los temas de clase con el desarrollo de SIGHA. Parto del informe y del UML que hemos construido en grupo. Las ideas siguientes son propuestas de trabajo y no afirman que el sistema ya esté implementado.

## Fundamentos de Python

### Selección y comprobación de días

Propongo utilizar una lista de días académicos y una función para convertir una selección numérica en su día correspondiente. Los condicionales revisarían el rango permitido y un bucle mostraría las opciones. Probaría selecciones válidas e inválidas para evitar que se construyan horarios con un día que no esté contemplado.

## Clases objetos y métodos

### Estudiantes relacionados con su curso

Propongo precisar los objetos Estudiante con los datos del UML y su relación con Curso. La consulta del estudiante obtendría el horario del curso o paralelo al que pertenece. Comprobaría que dos estudiantes del mismo grupo consulten la misma planificación, sin registrar por duplicado cada asignación de clase.

## Encapsulamiento

### Modificación segura de un horario

Propongo que modificarAsignacion() revise una propuesta completa antes de cambiar el horario existente. Primero se validarían día, periodo y recursos; después se comprobarían los cruces. Si la propuesta no es válida, conservaríamos la asignación anterior. Probaría un cambio de aula aceptado y otro rechazado por ocupación.

## Herencia

### Estudiante como tipo de Persona

Propongo que Estudiante herede de Persona y añada sus datos específicos y su relación con el curso. Revisaría qué métodos puede reutilizar y cuáles necesita definir de otra forma. Evitaría hacerlo heredar de Docente, porque esa relación no representa nuestro proyecto. Esta mejora tendría que reflejarse en una revisión del UML.

## Abstracción

### Persona con una operación requerida

Propongo estudiar Persona como clase abstracta y exigir una operación consultar_horario(horarios) para sus clases concretas. La base reuniría los datos comunes, mientras Docente y Estudiante completarían la consulta que les corresponde. Con ABC y abstractmethod se evitaría crear una Persona genérica o una hija que deje esa operación pendiente.

## Polimorfismo

### Consulta según el tipo de persona

Propongo llamar consultar_horario() tanto sobre un docente como sobre un estudiante. El docente obtendría sus clases y el estudiante las de su curso. Comprobaría ambos resultados con la misma colección de horarios. Cada clase implementaría su propio comportamiento, siguiendo la operación común definida para las personas.

## Principios SOLID
Considero que los principios SOLID contribuyen a mejorar la calidad del software porque permiten organizar las funcionalidades de acuerdo con las necesidades del sistema. También ayudan a evitar clases demasiado extensas, métodos innecesarios y dependencias que pueden dificultar el mantenimiento del proyecto.

## Aporte: Segregación de interfaces (ISP)
Este principio propone utilizar interfaces pequeñas y específicas, evitando que las clases estén obligadas a implementar métodos que no necesitan.

## Aplicación en SIGHA:
Mi propuesta consiste en separar las operaciones según el tipo de usuario. Por ejemplo, los estudiantes tendrán funciones para consultar sus horarios, mientras que los administradores tendrán funciones para registrar, modificar y eliminar horarios, además de asignar aulas. Esto permitirá mantener una estructura más clara y adecuada para cada usuario.

## Patrones de comportamiento
Considero que los patrones de comportamiento permiten desarrollar sistemas más organizados al establecer cómo deben interactuar los objetos y cómo se ejecutarán las diferentes operaciones. Su aplicación facilita el mantenimiento del código y ayuda a evitar que una sola clase controle todos los procesos del programa.

## Aporte: Command (Comando)
Este patrón convierte una solicitud u operación en un objeto independiente que contiene la información necesaria para ejecutar una determinada acción.

## Aplicación en SIGHA:
Mi propuesta consiste en representar las acciones de registrar, modificar y eliminar horarios mediante comandos independientes. Esto permitirá organizar mejor las operaciones y, posteriormente, incorporar un historial de modificaciones o una función para deshacer determinados cambios.

## Relación con el trabajo del grupo

Mis ideas se complementan con las de los demás integrantes. Cuando dos propuestas se refieran a la misma clase u operación, las revisaremos juntas para acordar un solo diseño y evitar duplicaciones. Después podremos desarrollar y comprobar los cambios que adoptemos.

