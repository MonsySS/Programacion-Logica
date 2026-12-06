"""
ExoPet Advisor - Dominio (toda la base de conocimiento en diccionarios)

Orden del archivo:
    1. fuentes   -> de donde salio la informacion
    2. hechos    -> lo que dicen las fuentes (H1-H25)
    3. especies  -> una ficha por especie (rangos y opciones de captura)
    4. reglas    -> las reglas SI-ENTONCES que no son de rangos
    5. preguntas -> lo que la pantalla le va a ir preguntando al usuario
"""

categorias = ['reptil', 'ave', 'roedor']
etapas = ['cria', 'joven', 'adulto']


# 1. FUENTES DE INFORMACION
fuentes = {
    1: 'Vanderlip, S. L. (2006). The chinchilla handbook.',
    2: 'Long Island Avian and Exotic Vet Clinic. (s. f.). Guinea Pig Care Guide.',
    3: 'Madriguera Web. (s. f.). Cuidados básicos de los gerbiles de Mongolia.',
    4: 'Tiendanimal. (2024). Cuidados y mantenimiento del Gecko Leopardo.',
    5: 'Adame, R. C. (2026). Gecko crestado: guía completa de cuidados en México.',
    6: 'Staff, R. (2026). Cómo cuidar a un dragón barbudo: guía completa para principiantes.',
    7: 'Castillo Cortés, C. (2021). Protocolo de actuación frente a las urgencias más frecuentes en reptiles. Universidad de Lleida.',
    8: 'T, J. (2026). Cuidados de una ninfa: guía honesta para primerizos antes de adoptar.',
    9: 'NestBook. (2026). Guía de Cuidado y Cría del Diamante de Gould.',
    10: 'Mascotas, M. (2026). ¿Cómo cuidar a un Agapornis? Guía completa para principiantes.',
}

# 2. HECHOS   'ID': (hecho, especie o categoria, [fuente de origen])
hechos = {
    'H1': ('Los reptiles necesitan fuentes de calor y zonas frías para termorregular', 'reptil', [4, 5, 6]),
    'H2': ('El dragón barbudo necesita UVB para sintetizar D3 y absorber calcio; sin ella puede tener enfermedad ósea metabólica', 'dragon barbudo', [6, 7]),
    'H3': ('El dragón barbudo es omnívoro: más insectos de cría y más vegetales de adulto', 'dragon barbudo', [6]),
    'H4': ('El dragón barbudo vive solo en un terrario amplio; punto de calor 38-42 °C, zona fría 24-29 °C y humedad baja (30-40%)', 'dragon barbudo', [6]),
    'H5': ('El geco leopardo es insectívoro y necesita calcio con vitamina D3 sobre los insectos', 'geco leopardo', [4]),
    'H6': ('El geco leopardo vive en terrario horizontal de piso seco con escondites; humedad 30-40% con refugio húmedo para la muda; zona caliente 28-32 °C y fría 22-26 °C', 'geco leopardo', [4]),
    'H7': ('El geco crestado es arborícola, necesita humedad de 60-80% y no tolera más de 28 °C', 'geco crestado', [5]),
    'H8': ('El geco crestado come alimento comercial especializado (insectos ocasionales) y necesita terrario vertical', 'geco crestado', [5]),
    'H9': ('Los reptiles pueden portar Salmonella; hay que lavarse las manos', 'reptil', [7]),
    'H10': ('La chinchilla casi no suda y tiene pelaje denso: riesgo de golpe de calor arriba de 25 °C (ideal 15-21 °C); necesita humedad baja (menos de 60%)', 'chinchilla', [1]),
    'H11': ('La chinchilla se limpia con baños de arena (2-3 por semana); mojarla causa hongos', 'chinchilla', [1]),
    'H12': ('La chinchilla come heno ilimitado y pellets; nada de alimentos con azúcar', 'chinchilla', [1]),
    'H13': ('El cuyo no produce vitamina C, necesita ingerirla a diario; su falta causa escorbuto', 'cuyo', [2]),
    'H14': ('El cuyo es social y se estresa cuando vive solo', 'cuyo', [2]),
    'H15': ('El cuyo necesita heno ilimitado, verduras, mucho espacio, piso que no sea de malla y temperatura de 18-24 °C', 'cuyo', [2]),
    'H16': ('El jerbo es de zonas desérticas: necesita cama profunda para excavar, arena para bañarse y poca humedad', 'jerbo de mongolia', [3]),
    'H17': ('Al jerbo no se le debe agarrar de la cola porque la piel se puede desprender', 'jerbo de mongolia', [3]),
    'H18': ('El jerbo come mezcla especializada, semillas y verdura moderadas; temperatura de 18-24 °C', 'jerbo de mongolia', [3]),
    'H19': ('El aguacate, chocolate, cafeína y alcohol son tóxicos para las aves', 'ave', [8, 9, 10]),
    'H20': ('Una dieta solo de semillas es desbalanceada para ninfas y agapornis', 'ninfa, agapornis', [8, 10]),
    'H21': ('La ninfa necesita jaula grande, tiempo fuera de la jaula, es mejor con compañero y vive entre 18-26 °C', 'ninfa', [8]),
    'H22': ('El diamante de Gould es sensible al frío (mínimo 20 °C), a corrientes de aire y al estrés; necesita espacio horizontal para volar', 'diamante de gould', [9]),
    'H23': ('El diamante de Gould come mezcla para pinzones, verduras y proteína; mejor en pareja o grupo', 'diamante de gould', [9]),
    'H24': ('Los agapornis son muy sociales; solos o aburridos pueden arrancarse las plumas', 'agapornis', [10]),
    'H25': ('El agapornis necesita jaula amplia con juguetes para morder y vive entre 18-26 °C', 'agapornis', [10]),
    'H26': ('Chocolate, café, cebolla, ajo, aguacate, patata cruda, comida procesada, lácteos y semillas/huesos de fruta son prohibidos para roedores', 'roedor', [1, 2, 3]),
    'H27': ('La chinchilla no tolera grasas, azúcar ni humedad excesiva: evitar frutos secos, verduras acuosas, fruta fresca y heno de alfalfa en adultos', 'chinchilla', [1]),
    'H28': ('El jerbo es omnívoro pero no debe comer pienso de cuyo/conejo, exceso de fruta o verdura fresca, uvas, pasas, cítricos ni alimentos pegajosos', 'jerbo de mongolia', [3]),
    'H29': ('Luciérnagas, insectos silvestres, aguacate, cebolla, ajo, ruibarbo, papa cruda, hongos, cítricos, comida humana y presas muy grandes son peligrosos para reptiles', 'reptil', [4, 5, 6, 7]),
    'H30': ('El dragón barbudo debe evitar espinaca, acelga, betabel, exceso de lechuga iceberg/apio, col/brócoli diario e insectos muy grasos como base', 'dragon barbudo', [6]),
    'H31': ('El geco leopardo es insectívoro estricto: no digiere frutas, verduras ni papillas, y los insectos en descomposición causan infecciones', 'geco leopardo', [4]),
    'H32': ('El geco crestado requiere papilla comercial específica (CGD) fresca: evitar papillas de bebé, comida de perro/gato, exceso de plátano/frambuesas y papilla vieja', 'geco crestado', [5]),  
}

# 3. ESPECIES (una ficha por especie)
#   categoria: a que categoria pertenece
#   rangos:    variable -> min, max y hecho del que sale. Opcionales:
#              critico ('alta' o 'baja'): ese lado es alerta critica
#              tipo: 'alerta' o 'recomendacion' (por defecto temp=alerta, humedad=recomendacion)
#              accion_alta / accion_baja: texto propio en vez del generico
#                   dieta_opciones / habitat_opciones: lo que la pantalla le muestra al usuario

toxicos = ['aguacate', 'chocolate', 'cafeina', 'alcohol']
toxicos_roedores = [
    'chocolate, cafe, cebolla, ajo, aguacate, papa cruda',
    'comida procesada (pan, galletas, frituras, sal, azucar)',
    'lacteos',
    'semillas o huesos de fruta',
]
toxicos_reptiles = [
    'luciernagas o insectos silvestres',
    'aguacate, cebolla, ajo, puerro o cebollin',
    'ruibarbo, papa cruda o champinones',
    'citricos (naranja, limon, toronja, mandarina)',
    'chocolate, lacteos, cafe, alcohol o comida humana',
    'presas mas grandes que el espacio entre sus ojos',
]

especies = {
    'dragon barbudo': {
        'categoria': 'reptil',
        'rangos': {
            'temp_caliente': {'min': 38, 'max': 42, 'hecho': 'H4'},
            'temp_fria': {'min': 24, 'max': 29, 'hecho': 'H4'},
            'humedad': {'min': 30, 'max': 40, 'hecho': 'H4'},
        },
        'dieta_opciones': [
            'mayormente insectos', 'mayormente vegetales', 'mezcla equilibrada',
            'espinaca, acelga o betabel',
            'lechuga iceberg o apio en exceso',
            'col, brocoli o coliflor a diario',
            'insectos muy grasos (gusanos de la miel o zophobas) como base'
        ] + toxicos_reptiles,
        'habitat_opciones': ['terrario amplio', 'uvb', 'lampara de calor'],
    },
    'geco leopardo': {
        'categoria': 'reptil',
        'rangos': {
            'temp_caliente': {'min': 28, 'max': 32, 'hecho': 'H6'},
            'temp_fria': {'min': 22, 'max': 26, 'hecho': 'H6'},
            'humedad': {'min': 30, 'max': 40, 'hecho': 'H6',
                        'accion_alta': 'Mantener el terrario seco y dejar solo un refugio húmedo para la muda'},
        },
        'dieta_opciones': [
            'insectos', 'calcio con d3',
            'frutas o verduras',
            'pellets o papillas de fruta',
            'insectos muertos en descomposicion'
        ] + toxicos_reptiles,
        'habitat_opciones': ['terrario horizontal', 'piso seco', 'escondites', 'refugio humedo'],
    },
    'geco crestado': {
        'categoria': 'reptil',
        'rangos': {
            'temp_caliente': {'min': 22, 'max': 28, 'hecho': 'H7', 'critico': 'alta',
                              'accion_alta': 'Enfriar el terrario de inmediato'},
            'temp_fria': {'min': 22, 'max': 28, 'hecho': 'H7', 'critico': 'alta',
                          'accion_alta': 'Enfriar el terrario de inmediato'},
            'humedad': {'min': 60, 'max': 80, 'hecho': 'H7', 'tipo': 'alerta',
                        'accion_baja': 'Aumentar el rociado nocturno hasta mantener 60-80% de humedad'},
        },
        'dieta_opciones': [
            'alimento comercial', 'insectos',
            'papillas para bebes o yogures',
            'comida para perro o gato',
            'frambuesas o platano en exceso',
            'papilla con trigo/arroz/salvado o con mas de 24 horas'
        ] + toxicos_reptiles,
        'habitat_opciones': ['terrario vertical', 'ramas', 'plantas'],
    },
    'chinchilla': {
        'categoria': 'roedor',
        'rangos': {
            'temp': {'min': 15, 'max': 25, 'hecho': 'H10', 'critico': 'alta',
                     'accion_alta': 'Enfriar el ambiente de inmediato: riesgo de golpe de calor'},
            'humedad': {'min': 0, 'max': 60, 'hecho': 'H10'},
        },
        'dieta_opciones': [
                'heno', 'heno de alfalfa', 'pellets', 'azucar', 'dulces',
                'frutos secos o semillas', 'verduras acuosas (lechuga, tomate, brocoli)',
                'fruta fresca o pasas'
            ] + toxicos_roedores,
        'habitat_opciones': ['repisas', 'rueda', 'bano de arena'],
    },
    'cuyo': {
        'categoria': 'roedor',
        'rangos': {'temp': {'min': 18, 'max': 24, 'hecho': 'H15'}},
        'dieta_opciones': ['heno', 'verduras', 'vitamina c'] + toxicos_roedores,
        'habitat_opciones': ['espacio amplio', 'piso solido', 'piso de malla'],
    },
    'jerbo de mongolia': {
        'categoria': 'roedor',
        'rangos': {'temp': {'min': 18, 'max': 24, 'hecho': 'H18'}},
        'dieta_opciones': [
            'mezcla para jerbos', 'semillas', 'verduras',
            'pienso de cuyo o conejo', 'exceso de fruta o verdura fresca',
            'uvas, pasas o citricos', 'alimentos pegajosos'
        ] + toxicos_roedores,
        'habitat_opciones': ['sustrato para excavar', 'arena para banarse', 'rueda'],
    },
    'ninfa': {
        'categoria': 'ave',
        'rangos': {'temp': {'min': 18, 'max': 26, 'hecho': 'H21'}},
        'dieta_opciones': ['pellets', 'semillas', 'verduras', 'fruta'] + toxicos,
        'habitat_opciones': ['jaula grande', 'tiempo fuera'],
    },
    'diamante de gould': {
        'categoria': 'ave',
        'rangos': {'temp': {'min': 20, 'max': 26, 'hecho': 'H22'}},
        'dieta_opciones': ['mezcla para pinzones', 'verduras', 'proteina'] + toxicos,
        'habitat_opciones': ['jaula larga'],
    },
    'agapornis': {
        'categoria': 'ave',
        'rangos': {'temp': {'min': 18, 'max': 26, 'hecho': 'H25'}},
        'dieta_opciones': ['pellets', 'semillas', 'fruta', 'verduras'] + toxicos,
        'habitat_opciones': ['jaula amplia', 'juguetes para morder'],
    },
}


# 4. REGLAS
#           para:  especie o categoria a la que aplica
#           si:    lista de condiciones (campo, operador, valor); todas deben cumplirse
#           hecho: hecho del que sale (de ahi se saca la fuente)

reglas = {
    'R3': {'para': 'reptil', 'si': [],
           'tipo': 'recomendacion',
           'entonces': 'Lavarse las manos después de manipular al animal o limpiar el terrario',
           'hecho': 'H9'},
    'R6': {'para': 'dragon barbudo', 'si': [('habitat', 'sin', 'uvb')],
           'tipo': 'alerta critica',
           'entonces': 'Instalar una lámpara UVB: sin ella corre riesgo de enfermedad ósea metabólica',
           'hecho': 'H2'},
    'R7': {'para': 'dragon barbudo', 'si': [('etapa', 'igual', 'adulto'), ('dieta', 'con', 'mayormente insectos')],
           'tipo': 'recomendacion',
           'entonces': 'Reducir los insectos y aumentar los vegetales',
           'hecho': 'H3'},
    'R8': {'para': 'dragon barbudo', 'si': [('etapa', 'igual', 'cria'), ('dieta', 'con', 'mayormente vegetales')],
           'tipo': 'recomendacion',
           'entonces': 'Aumentar la proporción de insectos',
           'hecho': 'H3'},
    'R9': {'para': 'dragon barbudo', 'si': [('num_animales', 'mayor', 1)],
           'tipo': 'alerta',
           'entonces': 'Separarlos: un solo dragón barbudo por terrario',
           'hecho': 'H4'},
    'R10': {'para': 'geco leopardo', 'si': [('dieta', 'sin', 'calcio con d3')],
            'tipo': 'recomendacion',
            'entonces': 'Espolvorear calcio con vitamina D3 sobre los insectos',
            'hecho': 'H5'},
    'R14': {'para': 'geco crestado', 'si': [('habitat', 'sin', 'terrario vertical')],
            'tipo': 'recomendacion',
            'entonces': 'Cambiar a un terrario vertical con ramas, hojas y plantas',
            'hecho': 'H8'},
    'R16': {'para': 'chinchilla', 'si': [('habitat', 'sin', 'bano de arena')],
            'tipo': 'recomendacion',
            'entonces': 'Agregar un área con arena especial para chinchillas (2-3 baños por semana)',
            'hecho': 'H11'},
    'R17': {'para': 'chinchilla', 'si': [('dieta', 'con_alguno', ['azucar', 'dulces'])],
            'tipo': 'alerta',
            'entonces': 'Retirar los alimentos con azúcar y dar heno ilimitado y pellets',
            'hecho': 'H12'},
    'R18': {'para': 'cuyo', 'si': [('dieta', 'sin', 'vitamina c')],
            'tipo': 'alerta critica',
            'entonces': 'Incluir vitamina C a diario: su falta causa escorbuto',
            'hecho': 'H13'},
    'R19': {'para': 'cuyo', 'si': [('num_animales', 'igual', 1)],
            'tipo': 'recomendacion',
            'entonces': 'Conseguirle una pareja o compañero',
            'hecho': 'H14'},
    'R20': {'para': 'cuyo', 'si': [('habitat', 'con', 'piso de malla')],
            'tipo': 'alerta critica',
            'entonces': 'Reemplazar el piso de malla por uno sólido',
            'hecho': 'H15'},
    'R21': {'para': 'jerbo de mongolia', 'si': [('habitat', 'sin', 'sustrato para excavar')],
            'tipo': 'recomendacion',
            'entonces': 'Agregar sustrato profundo para excavar y arena para bañarse',
            'hecho': 'H16'},
    'R22': {'para': 'ave', 'si': [('dieta', 'con_alguno', toxicos)],
            'tipo': 'alerta critica',
            'entonces': 'Retirar de inmediato el alimento tóxico (aguacate, chocolate, cafeína o alcohol)',
            'hecho': 'H19'},
    'R23': {'para': ['ninfa', 'agapornis'], 'si': [('dieta', 'solo', ['semillas'])],
            'tipo': 'recomendacion',
            'entonces': 'Incorporar pellets, verduras y fruta moderada: solo semillas es una dieta desbalanceada',
            'hecho': 'H20'},
    'R24': {'para': 'diamante de gould', 'si': [('habitat', 'sin', 'jaula larga')],
            'tipo': 'recomendacion',
            'entonces': 'Cambiar a una jaula larga que le permita volar',
            'hecho': 'H22'},
    'R25': {'para': 'agapornis', 'si': [('num_animales', 'igual', 1)],
            'tipo': 'recomendacion',
            'entonces': 'Convivir más con él, darle juguetes o conseguirle un compañero',
            'hecho': 'H24'},
    'R26': {'para': 'ninfa', 'si': [('num_animales', 'igual', 1), ('habitat', 'sin', 'tiempo fuera')],
            'tipo': 'recomendacion',
            'entonces': 'Darle tiempo fuera de la jaula a diario o considerar un compañero',
            'hecho': 'H21'},
    'R27': {'para': 'roedor', 'si': [('dieta', 'con_alguno', toxicos_roedores)],
            'tipo': 'alerta critica',
            'entonces': 'Retirar de inmediato alimentos tóxicos, procesados, lácteos o semillas/huesos de fruta',
            'hecho': 'H26'},

    # Específicas de chinchilla
    'R28': {'para': 'chinchilla', 'si': [('dieta', 'con', 'frutos secos o semillas')],
            'tipo': 'alerta',
            'entonces': 'Eliminar frutos secos y semillas: tienen demasiada grasa para su hígado y digestión',
            'hecho': 'H27'},
    'R29': {'para': 'chinchilla', 'si': [('dieta', 'con', 'verduras acuosas (lechuga, tomate, brocoli)')],
            'tipo': 'alerta',
            'entonces': 'Evitar verduras muy acuosas o que generan gases: provocan diarreas graves',
            'hecho': 'H27'},
    'R30': {'para': 'chinchilla', 'si': [('dieta', 'con', 'fruta fresca o pasas')],
            'tipo': 'recomendacion',
            'entonces': 'Evitar fruta fresca y pasas por su alto contenido de azúcar',
            'hecho': 'H27'},
    'R31': {'para': 'chinchilla', 'si': [('etapa', 'igual', 'adulto'), ('dieta', 'con', 'heno de alfalfa')],
            'tipo': 'alerta',
            'entonces': 'Cambiar el heno de alfalfa por heno Timothy o de gramíneas: el exceso de calcio causa cálculos urinarios en adultos',
            'hecho': 'H27'},

    # Específicas de jerbo de Mongolia
    'R32': {'para': 'jerbo de mongolia', 'si': [('dieta', 'con', 'pienso de cuyo o conejo')],
            'tipo': 'alerta',
            'entonces': 'Cambiar a mezcla especializada para jerbos: el pienso de cuyo o conejo no cubre su proteína ni energía',
            'hecho': 'H28'},
    'R33': {'para': 'jerbo de mongolia', 'si': [('dieta', 'con', 'exceso de fruta o verdura fresca')],
            'tipo': 'alerta',
            'entonces': 'Reducir la fruta y verdura fresca: al ser desérticos, el exceso de agua les causa diarrea',
            'hecho': 'H28'},
    'R34': {'para': 'jerbo de mongolia', 'si': [('dieta', 'con', 'uvas, pasas o citricos')],
            'tipo': 'alerta',
            'entonces': 'Retirar uvas, pasas y cítricos por riesgo renal, acidez y exceso de azúcar',
            'hecho': 'H28'},
    'R35': {'para': 'jerbo de mongolia', 'si': [('dieta', 'con', 'alimentos pegajosos')],
            'tipo': 'alerta critica',
            'entonces': 'Retirar alimentos pegajosos (como mantequilla de maní o dulces blandos) por riesgo de asfixia',
            'hecho': 'H28'},

    # Prohibidos para los 3 reptiles
    'R36': {'para': 'reptil', 'si': [('dieta', 'con_alguno', toxicos_reptiles)],
            'tipo': 'alerta critica',
            'entonces': 'Retirar de inmediato alimentos tóxicos, insectos silvestres, comida humana o presas más grandes que el espacio entre sus ojos',
            'hecho': 'H29'},

    # Específicas de dragón barbudo
    'R37': {'para': 'dragon barbudo', 'si': [('dieta', 'con', 'espinaca, acelga o betabel')],
            'tipo': 'alerta',
            'entonces': 'Evitar espinaca, acelga y hojas de betabel: sus oxalatos bloquean el calcio y provocan enfermedad metabólica ósea',
            'hecho': 'H30'},
    'R38': {'para': 'dragon barbudo', 'si': [('dieta', 'con', 'lechuga iceberg o apio en exceso')],
            'tipo': 'recomendacion',
            'entonces': 'Reducir la lechuga iceberg y el apio: aportan pocos nutrientes y causan diarrea o deshidratación',
            'hecho': 'H30'},
    'R39': {'para': 'dragon barbudo', 'si': [('dieta', 'con', 'col, brocoli o coliflor a diario')],
            'tipo': 'alerta',
            'entonces': 'No dar col, brócoli o coliflor a diario: contienen bociógenos que afectan la tiroides',
            'hecho': 'H30'},
    'R40': {'para': 'dragon barbudo', 'si': [('dieta', 'con', 'insectos muy grasos (gusanos de la miel o zophobas) como base')],
            'tipo': 'alerta',
            'entonces': 'Usar gusanos de la miel o zophobas solo como premio ocasional: como base causan hígado graso y obesidad',
            'hecho': 'H30'},

    # Específicas de geco leopardo
    'R41': {'para': 'geco leopardo', 'si': [('dieta', 'con', 'frutas o verduras')],
            'tipo': 'alerta',
            'entonces': 'Retirar frutas y verduras: es insectívoro estricto y no digiere materia vegetal',
            'hecho': 'H31'},
    'R42': {'para': 'geco leopardo', 'si': [('dieta', 'con', 'pellets o papillas de fruta')],
            'tipo': 'alerta',
            'entonces': 'Cambiar a insectos vivos espolvoreados con calcio y vitaminas en lugar de pellets o papillas',
            'hecho': 'H31'},
    'R43': {'para': 'geco leopardo', 'si': [('dieta', 'con', 'insectos muertos en descomposicion')],
            'tipo': 'alerta critica',
            'entonces': 'Desechar insectos muertos o mal almacenados por alto riesgo de infecciones bacterianas',
            'hecho': 'H31'},

    # Específicas de geco crestado
    'R44': {'para': 'geco crestado', 'si': [('dieta', 'con', 'papillas para bebes o yogures')],
            'tipo': 'alerta',
            'entonces': 'Retirar papillas para bebés y yogures: tienen exceso de azúcar y no cubren el equilibrio calcio-fósforo',
            'hecho': 'H32'},
    'R45': {'para': 'geco crestado', 'si': [('dieta', 'con', 'comida para perro o gato')],
            'tipo': 'alerta critica',
            'entonces': 'Retirar de inmediato la comida para perro o gato: sus niveles de proteína, grasa y vitaminas A/D son tóxicos',
            'hecho': 'H32'},
    'R46': {'para': 'geco crestado', 'si': [('dieta', 'con', 'frambuesas o platano en exceso')],
            'tipo': 'alerta',
            'entonces': 'Evitar exceso de frambuesas o plátano fuera de una fórmula balanceada porque bloquean la absorción de calcio',
            'hecho': 'H32'},
    'R47': {'para': 'geco crestado', 'si': [('dieta', 'con', 'papilla con trigo/arroz/salvado o con mas de 24 horas')],
            'tipo': 'alerta',
            'entonces': 'Usar papilla comercial específica (CGD) sin cereales y retirarla antes de 24 horas para evitar fermentación',
            'hecho': 'H32'},
}


# 5. PREGUNTAS 
#               tipo: 'opcion' (elige una), 'multiple' (elige varias) o 'numero'
#               rango: True -> solo se pregunta si la especie tiene ese rango en su ficha

preguntas = {
    'categoria': {'texto': '¿En qué categoría está tu mascota?', 'tipo': 'opcion'},
    'especie': {'texto': '¿Cuál es su especie?', 'tipo': 'opcion'},
    'etapa': {'texto': '¿En qué etapa de vida está?', 'tipo': 'opcion'},
    'temp_caliente': {'texto': '¿Qué temperatura hay en la zona caliente? (°C)', 'tipo': 'opcion', 'rango': True},
    'temp_fria': {'texto': '¿Qué temperatura hay en la zona fría? (°C)', 'tipo': 'opcion', 'rango': True},
    'temp': {'texto': '¿Qué temperatura hay donde vive? (°C)', 'tipo': 'opcion', 'rango': True},
    'humedad': {'texto': '¿Qué humedad hay donde vive? (%)', 'tipo': 'opcion', 'rango': True},
    'dieta': {'texto': '¿Qué come? (marca todo lo que aplique)', 'tipo': 'multiple'},
    'habitat': {'texto': '¿Qué tiene en su hábitat? (marca todo lo que aplique)', 'tipo': 'multiple'},
    'num_animales': {'texto': '¿Cuántos animales de su especie viven juntos? (1 si vive solo)', 'tipo': 'opcion'},
}