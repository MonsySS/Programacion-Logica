"""
PetAdvisor
Lee los diccionarios de Dominio.py y hace tres cosas:
    1. siguiente_pregunta() -> le dice a la pantalla que preguntar
    2. evaluar()            -> compara las respuestas contra la base de conocimiento
    3. revisar_base()       -> checa que no haya errores de dedo en Dominio.py
"""

from dominio2 import *

# OPERADORES (las condiciones de las reglas usan estos nombres)
operadores = {
    'con':        lambda dato, v: v in dato,                 # el conjunto contiene v
    'sin':        lambda dato, v: v not in dato,             # el conjunto NO contiene v
    'con_alguno': lambda dato, v: len(set(dato) & set(v)) > 0,  # contiene al menos uno de v
    'solo':       lambda dato, v: set(dato) == set(v),       # contiene unicamente v
    'igual':      lambda dato, v: dato == v,
    'mayor':      lambda dato, v: dato > v,
    'menor':      lambda dato, v: dato < v,
}

# FUNCIONES AUXILIARES
def limpiar(texto):
    """minusculas, sin espacios de sobra y sin acentos"""
    texto = str(texto).lower().strip()
    for letra, cambio in {'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u', 'ñ': 'n'}.items():
        texto = texto.replace(letra, cambio)
    return texto


def normalizar(respuestas):
    """prepara las respuestas: limpia los textos, convierte dieta y habitat
        en conjuntos y agrega la categoria segun la especie"""
    datos = {}
    for campo, valor in respuestas.items():
        if isinstance(valor, (list, set, tuple)):
            datos[campo] = {limpiar(v) for v in valor}
        elif isinstance(valor, str):
            datos[campo] = limpiar(valor)
        else:
            datos[campo] = valor
    # si el usuario no marco nada, queda como conjunto vacio
    for campo in ('dieta', 'habitat'):
        datos.setdefault(campo, set())
    if datos.get('especie') in especies:
        datos['categoria'] = especies[datos['especie']]['categoria']
    if isinstance(datos.get('num_animales'), str):
        datos['num_animales'] = 1 if datos['num_animales'].startswith('1') else 2
    return datos


def cumple(condiciones, datos):
    """True si se cumplen TODAS las condiciones (campo, operador, valor)"""
    for campo, operador, valor in condiciones:
        dato = datos.get(campo)
        if dato is None or not operadores[operador](dato, valor):
            return False
    return True


def aplica(para, datos):
    """la regla aplica si 'para' es la especie o la categoria de la mascota"""
    nombres = [para] if isinstance(para, str) else para
    return datos['especie'] in nombres or datos['categoria'] in nombres


def fuentes_de(id_hecho):
    """regresa la lista de fuentes (texto completo) de un hecho"""
    return [fuentes[f] for f in hechos[id_hecho][2]]


# PREGUNTAS (para la pantalla)
def siguiente_pregunta(respuestas):
    """regresa el id de la siguiente pregunta que falta contestar o None
        si ya se contestaron todas. La pantalla la llama despues de cada respuesta"""
    datos = normalizar(respuestas)
    for id_p, p in preguntas.items():
        if id_p in respuestas:
            continue
        # las preguntas de temperatura/humedad solo se hacen si la especie tiene ese rango
        if p.get('rango') and id_p not in especies[datos['especie']]['rangos']:
            continue
        return id_p
    return None

def opciones(id_p, respuestas):
    """regresa las opciones que aplican en una pregunta"""
    datos = normalizar(respuestas)
    if id_p == 'categoria':
        return categorias
    if id_p == 'especie':
        return [e for e, f in especies.items() if f['categoria'] == datos['categoria']]
    if id_p == 'etapa':
        return etapas
    if id_p == 'dieta':
        return especies[datos['especie']]['dieta_opciones']
    if id_p == 'habitat':
        return especies[datos['especie']]['habitat_opciones']
    if id_p == 'num_animales':
        return ['1 (vive solo)', '2 o más']
    if 'especie' in datos and id_p in especies[datos['especie']]['rangos']:
        r = especies [datos['especie']]['rangos'][id_p]
        u = unidad[id_p]
        if r['min'] ==0: 
            return [f"{r['max']}{u} o menos", f"Más de {r['max']}{u}"]
        return [f"Menos de {r['min']}{u}", f"Entre {r['min']} y {r['max']}{u}", f"Más de {r['max']}{u}"]
    return None

# EVALUACION

nombre_var = {'temp_caliente': 'la temperatura de la zona caliente',
              'temp_fria': 'la temperatura de la zona fría',
              'temp': 'la temperatura', 'humedad': 'la humedad'}
unidad = {'temp_caliente': ' °C', 'temp_fria': ' °C', 'temp': ' °C', 'humedad': '%'}


def resultado_rango(var, valor, r):
    """arma el resultado cuando un valor esta fuera de su rango; si esta
        dentro regresa None"""
    if valor.startswith('menos de'):
        lado = 'baja'
    elif valor.startswith('mas de'):
        lado = 'alta'
    else:
        return None

    # tipo: critico si ese lado esta marcado, si no el que diga la ficha o el de por defecto
    if r.get('critico') == lado:
        tipo = 'alerta critica'
    else:
        tipo = r.get('tipo', 'recomendacion' if var == 'humedad' else 'alerta')

    # accion: la propia de la ficha o una generica
    verbo = 'Aumentar' if lado == 'baja' else 'Reducir'
    generica = '%s %s hasta el rango de %s-%s%s' % (
        verbo, nombre_var[var], r['min'], r['max'], unidad[var])
    mensaje = r.get('accion_' + lado, generica)
    return {'id': 'rango ' + var, 'tipo': tipo, 'mensaje': mensaje, 'hecho': r['hecho']}


def evaluar(respuestas):
    """compara las respuestas contra la ficha de la especie y las reglas.
        Regresa una lista de resultados: tipo, mensaje, hecho y fuentes.
        Primero salen las alertas criticas, luego las alertas y al final las recomendaciones"""
    datos = normalizar(respuestas)
    ficha = especies[datos['especie']]
    resultados = []

    # 1. rangos de temperatura y humedad
    for var, rango in ficha['rangos'].items():
        if datos.get(var) is not None:
            res = resultado_rango(var, datos[var], rango)
            if res:
                resultados.append(res)

    # 2. reglas SI-ENTONCES
    for id_regla, regla in reglas.items():
        if aplica(regla['para'], datos) and cumple(regla['si'], datos):
            resultados.append({'id': id_regla, 'tipo': regla['tipo'],
                               'mensaje': regla['entonces'], 'hecho': regla['hecho']})

    # 3. agregar la fuente de cada resultado y ordenar
    for res in resultados:
        res['fuentes'] = fuentes_de(res['hecho'])
    orden = {'alerta critica': 0, 'alerta': 1, 'recomendacion': 2}
    resultados.sort(key=lambda r: orden[r['tipo']])
    return resultados


def mostrar(resultados):
    """imprime los resultados (la pantalla puede usar la misma lista)"""
    if not resultados:
        print("  Todo en orden: no hay alertas ni recomendaciones.")
    for r in resultados:
        print("  [%s] %s" % (r['tipo'].upper(), r['mensaje']))
        for f in r['fuentes']:
            print("      Fuente: " + f)



# REVISION DE LA BASE (detecta errores de dedo en Dominio.py)

def revisar_base():
    """regresa una lista de problemas encontrados (vacia si todo esta bien)"""
    problemas = []
    # los rangos deben apuntar a hechos que existen
    for nombre, ficha in especies.items():
        for var, r in ficha['rangos'].items():
            if r['hecho'] not in hechos:
                problemas.append("%s: %s apunta a un hecho que no existe" % (nombre, var))
    # los hechos deben apuntar a fuentes que existen
    for id_h, (texto, esp, lista) in hechos.items():
        for f in lista:
            if f not in fuentes:
                problemas.append("%s cita la fuente %s que no existe" % (id_h, f))
    # las reglas: hecho existente, 'para' valido y valores que si se ofrecen al usuario
    for id_r, regla in reglas.items():
        if regla['hecho'] not in hechos:
            problemas.append(id_r + ": hecho inexistente")
        nombres = [regla['para']] if isinstance(regla['para'], str) else regla['para']
        afectadas = []
        for n in nombres:
            if n in especies:
                afectadas.append(n)
            elif n in categorias:
                afectadas += [e for e, f in especies.items() if f['categoria'] == n]
            else:
                problemas.append(id_r + ": '" + n + "' no es especie ni categoria")
        for campo, op, valor in regla['si']:
            if campo in ('dieta', 'habitat'):
                valores = valor if isinstance(valor, list) else [valor]
                for e in afectadas:
                    for v in valores:
                        if v not in especies[e][campo + '_opciones']:
                            problemas.append("%s: '%s' no esta en las opciones de %s (%s)" % (id_r, v, e, campo))
    return problemas

