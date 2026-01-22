CLINICAL MANAGEMENT SYSTEM – MÓDULO ODOO
=======================================

DESCRIPCIÓN GENERAL
-------------------
Este módulo personalizado para Odoo 18 implementa un sistema básico de gestión clínica,
permitiendo administrar pacientes, profesionales de la salud y turnos médicos.

El desarrollo sigue buenas prácticas de Odoo, utilizando correctamente el ORM,
campos calculados, relaciones entre modelos y validaciones de negocio.

TECNOLOGÍAS UTILIZADAS
---------------------
- Odoo 18
- Python (ORM de Odoo)
- PostgreSQL
- Arquitectura MVC

MODELOS IMPLEMENTADOS
--------------------

1) PACIENTES (historia.clinica.pacientes)
- Gestión de datos personales
- Nombre completo calculado automáticamente
- Información de contacto y obra social
- Carga de imágenes médicas
- Relación con turnos

2) PROFESIONALES (clinical.profesional)
- Datos personales y profesionales
- Información de facturación
- Matrícula, especialidad y sector
- Estado activo/inactivo
- Relación con turnos

3) TURNOS (turnos.pacientes)
- Asignación de turnos por fecha y duración
- Cálculo automático de hora de finalización
- Control de estados del turno
- Validación de solapamiento por profesional

VALIDACIONES IMPLEMENTADAS
--------------------------
- No permite turnos superpuestos
- Excluye turnos cancelados o no asistidos
- Validación en creación y modificación

HABILIDADES DEMOSTRADAS
----------------------
- Desarrollo backend en Odoo
- ORM y relaciones entre modelos
- Campos calculados y almacenados
- Validaciones de negocio
- Sobrescritura de métodos CRUD

AUTOR
-----
Desarrollador Ignacio Gonzalez
