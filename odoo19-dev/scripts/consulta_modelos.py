#clase 12-08-2026
#Inicia de modelo 
Equipo=env['equipo.prestamos.equipo']
#recuperar datos de la base de datos
equipos = Equipo.search([])
etiquetas = env['equipos_prestamo.etiqueta'].search([])
equipo = Equipo.search([], limit=1)
if equipo:
    print("Equipo nombre", equipo.name)
else:
    print("No hay equipos registrados")
#imprimir ids
equipos
etiquetas.ids

#ver lista de un campo especifico 
env['equipos_prestamo.etiqueta'].search([]).mapped('name')


#tamaño de un arreglo de modelos 
len(env['equipo.prestamos.equipo'].search([]))
len(env['equipos_prestamo.etiqueta'].search([]))

#filtrar datos de base de datos 
equipos.filtered(lambda e: e.estado == 'disponible')


#ordenar por un campo?
equipos.sorted(key=lambda e: (e.categoria, e.name))


#borrar cache de shell
env.cr.rollback()
#volver a montar los modelos y consultar la base de datos
env.invalidate_all()

#------------------------------------------------------------------#
#para hacer grupos con la base de datos
a =Equipo.browse([1,2,3])
b =Equipo.browse([2,3])



#union
a | b
#interseccion 
a & b
#diferencia
a - b


#recorrer un recordset
for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo'+prestamo.equipo_id.name)

Equipo=env['equipo.prestamos.prestamo']
equipos=Equipo.search([])
for prestamo in equipos:
    print("Nombre del equipo:"+prestamo.equipo_id.name)
    if(prestamo.equipo_id):
        print("Categoría:"+prestamo.equipo_id.categoria)
        
#clase 12-09-2026
# Contexto usuario
env.user.name

# Consulta de grupos de Usuarios
env.ref("base.group_user")

# Consulta de contexto
env.context
{"lang": "en_US", "tz": "Europe/Brussels", "uid": 1}

# sudo - privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])

#Consultas
Equipo.search([('estado', '=', 'disponible')])
Equipo.search([('estado', '=', 'disponible'),('name', '=','nueva laptop')])


for equipo in env['equipo.prestamos.equipo'].search([]):
    print("Equipo nombre", equipo.name)
    print("Equipo codigo", equipo.codigo)

Equipo nombre HP
Equipo codigo 1234
Equipo nombre SILLA GAMER ROSA
Equipo codigo 12334
Equipo nombre MONITOR 24
Equipo codigo 3435
Equipo nombre IMPRESORA LASER
Equipo codigo INV01
Equipo nombre IMPRESORA INYECCION DE TINTA
Equipo codigo INV02

>>> Equipo.search([('estado', "in",['disponible', 'mantenimiento'])])
equipo.prestamos.equipo(2, 3, 4, 5, 6)
>>> equipos=Equipo.search([('estado', "in",['disponible', 'mantenimiento'])])
>>> equipos
equipo.prestamos.equipo(2, 3, 4, 5, 6)
>>> equipos=Equipo.search_count([('estado', "in",['disponible', 'mantenimiento'])])
>>> equipos
5

>>> equipos=Equipo.search_count([('estado', "not in",['disponible', 'mantenimiento'])])
>>> equipos
0


>>> equipos=Equipo.search_count([('name', 'like', 'moni')])
>>> equipos
0
>>> equipos=Equipo.search_count([('name', 'like', 'MONI')])
>>> equipos
1
>>> equipos=Equipo.search_count([('name', 'ilike', 'moni')])
>>> equipos
1
>>> 

>>> equipos=Equipo.search_count([('name', 'not ilike', 'moni')])
>>> equipos
4
>>> equipos=Equipo.search_count([('name', 'not like', 'moni')])
>>> equipos
5
>>> 


>>> equipos=Equipo.search_count([('id', '>=', 3)])
>>> equipos
4
>>> equipos=Equipo.search_count([('id', '<=', 3)])
>>> equipos
2
>>> 


>>> equipos=Equipo.search_count([('id', '<', 3)])
>>> equipos
1
>>> equipos=Equipo.search_count([('id', '>', 3)])
>>> equipos
3
>>> 

>>> equipos=Equipo.search_count([('|', '>', 3)])



env['equipo.prestamos.equipo'].search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'Impresora')])
equipo.prestamos.equipo(2, 3, 4, 5, 6)
>>> env['equipo.prestamos.equipo'].search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])
equipo.prestamos.equipo(2, 3, 4, 5, 6)
>>> 

>>> equipos=Equipo.search([('estado','=','disponible'),'|',('estado','=','disponible'),('categoria','=','proyector')])
>>> equipos
equipo.prestamos.equipo(2, 3, 4, 5, 6)
>>> 

def dominio_equipos(categoria=None, solo_disponibles=False):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return env['equipo.prestamos.equipo'].search(filtro)
