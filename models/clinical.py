from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from datetime import datetime, timedelta

class HistoriaClinicaPacientesModel(models.Model):
    _name = "historia.clinica.pacientes"
    _description = "Historia Clinica Pacientes"
    _rec_name = 'nombre_completo'  # Usa este campo como display

    apellido = fields.Char(string="Apellido del Paciente", required=True, help="Ingrese el Apellido del paciente")
    nombre = fields.Char(string="Nombre del Paciente", required=True)
    nombre_completo = fields.Char(
        string="Nombre completo",
        compute='_compute_nombre_completo',
        store=True  # Opcional: almacenar en BD para búsquedas
    )
    sexo = fields.Selection(
        selection=[('masculino', 'Masculino'), 
                ('femenino', 'Femenino')],
        string='Género del Paciente',
        required=True
    )
    tipo_documento = fields.Selection(
    selection=[
        ('dni', 'DNI'),
        ('le', 'LE'),
        ('lc', 'LC'),
        ('pass', 'PASS')
    ],
    string='Tipo de Documento',
    required=True
    )
    n_documento = fields.Char(string="Numero de Documento", required=True)
    f_nacimiento = fields.Date(string="Fecha de nacimiento", required=True)
    edad = fields.Integer(string="Edad del paciente")
    provincia = fields.Selection(
    selection=[
        ('buenos_aires', 'Buenos Aires'),
        ('catamarca', 'Catamarca'),
        ('chaco', 'Chaco'),
        ('chubut', 'Chubut'),
        ('cordoba', 'Córdoba'),
        ('corrientes', 'Corrientes'),
        ('entre_rios', 'Entre Ríos'),
        ('formosa', 'Formosa'),
        ('jujuy', 'Jujuy'),
        ('la_pampa', 'La Pampa'),
        ('la_rioja', 'La Rioja'),
        ('mendoza', 'Mendoza'),
        ('misiones', 'Misiones'),
        ('neuquen', 'Neuquén'),
        ('rio_negro', 'Río Negro'),
        ('salta', 'Salta'),
        ('san_juan', 'San Juan'),
        ('san_luis', 'San Luis'),
        ('santa_cruz', 'Santa Cruz'),
        ('santa_fe', 'Santa Fe'),
        ('santiago_del_estero', 'Santiago del Estero'),
        ('tierra_del_fuego', 'Tierra del Fuego'),
        ('tucuman', 'Tucumán'),
        ('ciudad_autonoma_bsas', 'Ciudad Autónoma de Buenos Aires')
    ],
    string='Provincia',
    required=True
    )
    localidad = fields.Char(string="Localidad")
    direccion = fields.Text(string="Domicilio del Paciente")
    cp = fields.Char(string="Codigo Postal")
    profesion = fields.Char(string="Profesion")
    telefono = fields.Char(string="Numero de Telefono")
    plan_asegurador = fields.Char(string="Plan Asegurador")
    plan_nro = fields.Char(string="Numero de Plan")
    plan_categ = fields.Char(string="Categoria de Plan")
    image_1 = fields.Image(string="Imagen 1")
    image_2 = fields.Image(string="Imagen 2")
    image_3 = fields.Image(string="Imagen 3")
    image_4 = fields.Image(string="Imagen 4")
    image_5 = fields.Image(string="Imagen 5")
    image_6 = fields.Image(string="Imagen 6")
    image_7 = fields.Image(string="Imagen 7")
    image_8 = fields.Image(string="Imagen 8")
    image_9 = fields.Image(string="Imagen 9")
    image_10 = fields.Image(string="Imagen 10")
    turno_id =  fields.One2many(
        comodel_name='turnos.pacientes',  # Modelo relacionado
        inverse_name='paciente_id',
        string='id turno'
    )
    @api.depends('nombre', 'apellido')
    def _compute_nombre_completo(self):
        for paciente in self:
            paciente.nombre_completo = f"{paciente.nombre} {paciente.apellido}"

class ClinicalProfesionalModel(models.Model):
    _name = "clinical.profesional"
    _description = "Profesionales"
    _rec_name = 'nombre_completo'  # Usa este campo como display

    #Profesional Datos Personales

    nombre = fields.Char(string="Nombre del Profesional")
    apellido= fields.Char(string="Apellido del Profesional")
    nombre_completo = fields.Char(
        string="Nombre completo",
        compute='_compute_nombre_completo',
        store=True  # Opcional: almacenar en BD para búsquedas
    )
    tipo_documento = fields.Selection(
    selection=[
        ('dni', 'DNI'),
        ('le', 'LE'),
        ('lc', 'LC'),
        ('pass', 'PASS')
    ],
    string='Tipo de Documento',
    required=True
    )
    n_documento = fields.Char(string="Numero de Documento", required=True)
    telefono = fields.Char(string="Numero de Telefono")
    f_nacimiento = fields.Date(string="Fecha de nacimiento", required=True)
    provincia = fields.Selection(
    selection=[
        ('buenos_aires', 'Buenos Aires'),
        ('catamarca', 'Catamarca'),
        ('chaco', 'Chaco'),
        ('chubut', 'Chubut'),
        ('cordoba', 'Córdoba'),
        ('corrientes', 'Corrientes'),
        ('entre_rios', 'Entre Ríos'),
        ('formosa', 'Formosa'),
        ('jujuy', 'Jujuy'),
        ('la_pampa', 'La Pampa'),
        ('la_rioja', 'La Rioja'),
        ('mendoza', 'Mendoza'),
        ('misiones', 'Misiones'),
        ('neuquen', 'Neuquén'),
        ('rio_negro', 'Río Negro'),
        ('salta', 'Salta'),
        ('san_juan', 'San Juan'),
        ('san_luis', 'San Luis'),
        ('santa_cruz', 'Santa Cruz'),
        ('santa_fe', 'Santa Fe'),
        ('santiago_del_estero', 'Santiago del Estero'),
        ('tierra_del_fuego', 'Tierra del Fuego'),
        ('tucuman', 'Tucumán'),
        ('ciudad_autonoma_bsas', 'Ciudad Autónoma de Buenos Aires')
    ],
    string='Provincia',
    required=True
    )
    localidad = fields.Char(string="Localidad")
    direccion = fields.Text(string="Domicilio del Profesional")
    cp = fields.Char(string="Codigo Postal")
    activo = fields.Selection(
    selection=[
        ('si', 'Si'),
        ('no', 'No')
    ],
    string='Profesional Activo?',
    required=True,
    default='si'
    )
    turno_id =  fields.One2many(
        comodel_name='turnos.pacientes',  # Modelo relacionado
        inverse_name='profesional_id',
        string='id turno'
    )

    #Profesional Facturacion

    cuit= fields.Char(string="CUIT")
    facturacion_matricula = fields.Selection(
        selection=[
            ('nacional', 'Nacional'),
            ('provincial', 'Provincial'),
            ('especialista', 'Especialista'),
            ('registro_medico', 'Registro Médico')
        ],
        string='Matrícula',
    )
    facturacion_nombre = fields.Char(string="Nombre")
    id_mercadopago = fields.Char(string="ID de Mercadopago")
    iva = fields.Selection(
        selection=[
            ('responsable_inscripto', 'Responsable Inscripto'),
            ('responsable_no_inscripto', 'Responsable No Inscripto'),
            ('consumidor_final', 'Consumidor Final'),
            ('no_responsable', 'No Responsable'),
            ('agente_percepcion', 'Agente de Percepción'),
            ('monotributista', 'Monotributista')
        ],
        string='IVA',
    )
    numero = fields.Char(string="Numero")
    email = fields.Char(string="E-mail")
    secret_mercadopago = fields.Char(string="Secret de Mercadopago")
    ingreso_bruto = fields.Integer(string="Ingresos Brutos")
    facturacion_direccion = fields.Text(string="Direccion")

    #profesional parte profesional

    titulo = fields.Selection(
        selection=[
            ('dr', 'Dr.'),
            ('dra', 'Dra.'),
            ('lic', 'Lic.'),
            ('enf', 'Enf.')
        ],
        string='Titulo',
    )
    profesional_matricula = fields.Selection(
        selection=[
            ('nacional', 'Nacional'),
            ('provincial', 'Provincial'),
        ],
        string='Matrícula',
    )
    profesional_numero = fields.Char(string="Numero")
    profesional_provincia = fields.Selection(
    selection=[
        ('buenos_aires', 'Buenos Aires'),
        ('catamarca', 'Catamarca'),
        ('chaco', 'Chaco'),
        ('chubut', 'Chubut'),
        ('cordoba', 'Córdoba'),
        ('corrientes', 'Corrientes'),
        ('entre_rios', 'Entre Ríos'),
        ('formosa', 'Formosa'),
        ('jujuy', 'Jujuy'),
        ('la_pampa', 'La Pampa'),
        ('la_rioja', 'La Rioja'),
        ('mendoza', 'Mendoza'),
        ('misiones', 'Misiones'),
        ('neuquen', 'Neuquén'),
        ('rio_negro', 'Río Negro'),
        ('salta', 'Salta'),
        ('san_juan', 'San Juan'),
        ('san_luis', 'San Luis'),
        ('santa_cruz', 'Santa Cruz'),
        ('santa_fe', 'Santa Fe'),
        ('santiago_del_estero', 'Santiago del Estero'),
        ('tierra_del_fuego', 'Tierra del Fuego'),
        ('tucuman', 'Tucumán'),
        ('ciudad_autonoma_bsas', 'Ciudad Autónoma de Buenos Aires')
    ],
    string='Provincia',
    )
    especialidad = fields.Char(string="Especialidad")
    servicio = fields.Selection(
        selection=[
            ('cardiologia', 'Cardiología'),
            ('cardiologia_infantil', 'Cardiología Infantil'),
            ('cirugia_general', 'Cirugía General'),
            ('general', 'General'),
            ('ginecologia', 'Ginecología'),
            ('kinesiologia', 'Kinesiología'),
            ('nutricion', 'Nutrición'),
            ('odontologia', 'Odontología'),
            ('psicologia_perinatal', 'Psicología Perinatal'),
            ('tocoginecologia', 'Tocoginecología')
        ],
        string='Servicio',
    )
    sector = fields.Selection(
        selection=[
            ('consultorio', 'Consultorio'),
            ('cuidados_especiales', 'Cuidados Especiales'),
            ('cuidados_intermedios', 'Cuidados Intermedios'),
            ('guardia', 'Guardia'),
            ('internacion_domiciliaria', 'Internacion Domiciliaria'),
            ('internacion_general_adultos', 'Internacion General de Adultos'),
            ('internacion_general_pediatrica', 'Internacion General Pediatrica'),
            ('internacion_vip', 'Internacion VIP'),
            ('uti_adultos', 'Unidad Terapia Intensiva de Adultos'),
            ('uti_pediatrica', 'Unidad Terapia Intensiva Pediatrica'),
            ('uti_neonatal', 'Unidad Terapia Intensiva Neonatal')
        ],
        string='Sector',
    )
    grupo_liquidacion = fields.Char(string="Grupo de Liquidacion")
    observacion = fields.Text(string="Observacion")
    grupo_trabajo = fields.Char(string="Grupo de Trabajo")
    atencion_default= fields.Char(string="Atencion Default Guardia")

    @api.depends('nombre', 'apellido')
    def _compute_nombre_completo(self):
        for profesional in self:
            profesional.nombre_completo = f"{profesional.nombre} {profesional.apellido}"    



class TurnosPacientesModel(models.Model):
    _name = "turnos.pacientes"
    _description = "Turnos de Pacientes"
    _order = "fecha_turno asc"

    # Campos básicos
    paciente_id = fields.Many2one(
        'historia.clinica.pacientes', 
        string="Paciente", 
        required=True, 
        ondelete="cascade",
        tracking=True
    )
    profesional_id = fields.Many2one(
        'clinical.profesional', 
        string="Profesional", 
        required=True, 
        ondelete="cascade",
        tracking=True
    )
    fecha_turno = fields.Datetime(
        string="Fecha y hora del turno", 
        required=True,
        tracking=True
    )
    duracion_turno = fields.Integer(
        string="Duración (minutos)", 
        default=30, 
        required=True,
        tracking=True
    )
    fecha_fin = fields.Datetime(
        string="Fin del turno", 
        compute="_compute_fecha_fin", 
        store=True
    )
    modalidad = fields.Selection([
        ('presencial', 'Presencial'),
        ('teleconsulta', 'Teleconsulta')
    ], 
    string='Modalidad',
    tracking=True)
    
    comentario = fields.Text(string="Comentario")
    estado = fields.Selection([
        ('programado', 'Programado'),
        ('confirmado', 'Confirmado'),
        ('completado', 'Completado'),
        ('cancelado', 'Cancelado'),
        ('no_asistio', 'No Asistió')
    ],
    string='Estado',
    default='programado',
    tracking=True)
    
    # Campos calculados
    paciente_nombre = fields.Char(
        string="Nombre del Paciente", 
        compute="_compute_paciente_nombre", 
        store=True
    )
    profesional_nombre = fields.Char(
        string="Nombre del Profesional", 
        compute="_compute_profesional_nombre", 
        store=True
    )
    name = fields.Char(
        string="Nombre del Evento", 
        compute="_compute_name", 
        store=True
    )
    
    # Métodos calculados
    @api.depends('paciente_id.nombre_completo')
    def _compute_paciente_nombre(self):
        for record in self:
            record.paciente_nombre = record.paciente_id.nombre_completo or ''

    @api.depends('profesional_id.nombre_completo')
    def _compute_profesional_nombre(self):
        for record in self:
            record.profesional_nombre = record.profesional_id.nombre_completo or ''

    @api.depends('profesional_id.nombre_completo', 'paciente_id.nombre_completo', 'fecha_turno')
    def _compute_name(self):
        for record in self:
            profesional = record.profesional_id.nombre_completo or 'Profesional'
            paciente = record.paciente_id.nombre_completo or 'Paciente'
            fecha = record.fecha_turno.strftime('%d/%m/%Y %H:%M') if record.fecha_turno else ''
            record.name = f"{profesional} con {paciente} - {fecha}"

    @api.depends('fecha_turno', 'duracion_turno')
    def _compute_fecha_fin(self):
        for turno in self:
            if turno.fecha_turno and turno.duracion_turno:
                turno.fecha_fin = turno.fecha_turno + timedelta(minutes=turno.duracion_turno)
            else:
                turno.fecha_fin = False
    
    # Validaciones
    @api.constrains('profesional_id', 'fecha_turno', 'fecha_fin')
    def _check_solapamiento_turnos(self):
        for turno in self:
            if not turno.fecha_turno or not turno.fecha_fin:
                continue
                
            # Buscar turnos existentes que se solapen
            dominio = [
                ('id', '!=', turno.id),
                ('profesional_id', '=', turno.profesional_id.id),
                ('fecha_turno', '<', turno.fecha_fin),
                ('fecha_fin', '>', turno.fecha_turno),
                ('estado', 'not in', ['cancelado', 'no_asistio']),
            ]
            
            turnos_solapados = self.search(dominio, limit=1)
            
            if turnos_solapados:
                raise ValidationError(
                    _("El turno se solapa con otro existente para el mismo profesional:\n"
                      "- Paciente: %s\n"
                      "- Horario: %s a %s\n"
                      "- Estado: %s") % (
                      turnos_solapados.paciente_nombre,
                      turnos_solapados.fecha_turno.strftime('%d/%m/%Y %H:%M'),
                      turnos_solapados.fecha_fin.strftime('%d/%m/%Y %H:%M'),
                      dict(turnos_solapados._fields['estado'].selection).get(turnos_solapados.estado)
                    )
                )
    
    # Sobreescritura de métodos CRUD
    @api.model_create_multi
    def create(self, vals_list):
        turnos = super().create(vals_list)
        turnos._check_solapamiento_turnos()  # Validación adicional
        return turnos

    def write(self, vals):
        res = super().write(vals)
        if any(field in vals for field in ['fecha_turno', 'duracion_turno', 'profesional_id', 'paciente_id', 'comentario', 'modalidad']):
            self._check_solapamiento_turnos()  # Validación al actualizar
        return res

    # Acciones
    def action_confirmar_turno(self):
        self.write({'estado': 'confirmado'})
        return True

    def action_cancelar_turno(self):
        self.write({'estado': 'cancelado'})
        return True
    
    def action_completar_turno(self):
        self.write({'estado': 'completado'})
        return True