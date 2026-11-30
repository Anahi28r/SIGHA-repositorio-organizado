# Propuestas de Ian Rafael Avila Delgado

[Volver a la presentación de SIGHA](../README.md)

Mis propuestas relacionan los temas de clase con el desarrollo de SIGHA. Parto del informe y del UML que hemos construido en grupo. Las ideas siguientes son propuestas de trabajo y no afirman que el sistema ya esté implementado.

## Fundamentos de Python

### Semana como matriz

Propongo representar la consulta semanal mediante una lista de listas: las filas corresponderían a periodos y las columnas a días. Recorrería esa estructura con bucles para mostrar las asignaturas y los bloques libres de un curso. Comprobaría que cada clase aparezca en la posición que corresponda a su día y periodo.

## Clases objetos y métodos

### Horario relacionado con sus recursos

Propongo precisar el constructor de Horario para que reciba objetos de Asignatura, Docente, Aula, Curso y Periodo. Así desarrollaríamos las relaciones de nuestro UML en lugar de repetir sus datos en textos aislados. Comprobaría que consultar el detalle del horario permita identificar correctamente todos sus recursos.

## Encapsulamiento

### Horas protegidas y actualización controlada

Propongo que Periodo mantenga controladas sus horas y permita consultarlas mediante métodos o propiedades. Antes de actualizarlas, revisaría que el fin sea posterior al inicio. Comprobaría que un cambio inválido no modifique el periodo que ya era correcto, para proteger las asignaciones que lo utilizan.

## Herencia

### Datos comunes en Persona

Propongo reunir nombre e identificación en Persona y utilizarla como base de Docente y Estudiante. Con ello evitaríamos repetir su inicialización. Revisaría los atributos comunes y plantearía esta generalización como una actualización de nuestro UML, que actualmente presenta a ambas entidades por separado.

## Abstracción

### Contrato para las consultas

Propongo definir ConsultaHorario como una clase abstracta que requiera el método consultar(). Esta base indicaría qué operación deben ofrecer las consultas concretas. Antes de implementarla, acordaría sus parámetros y su resultado: una colección de horarios. La base no se utilizaría para crear consultas sin un criterio concreto.

## Polimorfismo

### Una llamada para distintos criterios

Propongo utilizar consultar() tanto con una ConsultaPorCurso como con una ConsultaPorDocente. Cada objeto aplicaría su criterio y respondería con las asignaciones correspondientes. Comprobaría el comportamiento con un curso y un docente que tengan clases diferentes; la llamada sería la misma, pero sus resultados podrían ser distintos.

## Relación con el trabajo del grupo

Mis ideas se complementan con las de los demás integrantes. Cuando dos propuestas se refieran a la misma clase u operación, las revisaremos juntas para acordar un solo diseño y evitar duplicaciones. Después podremos desarrollar y comprobar los cambios que adoptemos.

## Principios SOLID

Considero que los principios SOLID son importantes en la programación orientada a objetos porque permiten desarrollar sistemas más organizados, comprensibles y fáciles de mantener. Su aplicación ayuda a distribuir correctamente las responsabilidades de las clases y evita que una modificación afecte innecesariamente a otras partes del sistema.

## Aporte específico: Responsabilidad única (SRP)
Este principio establece que una clase debe tener una sola responsabilidad y una única razón para cambiar. Su aplicación permite identificar errores con mayor facilidad y mantener una mejor organización del código.

## Aplicación en SIGHA:
Propongo separar el registro de horarios académicos del envío de notificaciones. Una clase se encargará de gestionar los horarios y otra de comunicar los cambios a los usuarios. Así, ambas funcionalidades podrán modificarse de manera independiente.

## PATRONES DE COMPORTAMIENTO

Considero que los patrones de comportamiento son importantes porque permiten organizar la comunicación y distribución de responsabilidades entre los objetos de un sistema. Su aplicación ayuda a resolver problemas relacionados con la ejecución de operaciones y evita concentrar demasiadas funciones en una sola clase.

## Aporte específico: Chain of Responsibility (Cadena de responsabilidad)
Este patrón permite que una solicitud pase por diferentes manejadores, donde cada uno realiza una comprobación y decide si el proceso puede continuar.

## Aplicación en SIGHA:
Propongo utilizar una cadena de validaciones para comprobar la disponibilidad de los docentes y detectar conflictos entre horarios, aulas y cursos antes de guardar un horario académico. Si alguna comprobación falla, el proceso se detendrá.
