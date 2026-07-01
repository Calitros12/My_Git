
def grupos_mund():
    # Esta función inicializa todos los grupos del Mundial con sus equipos
    # Cada equipo empieza con estadísticas en cero (ganados, empatados, perdidos, puntos)
    grupos={
        'Grupo A': [
            {'nombre': 'México', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Sudáfrica', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Corea del Sur', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'República Checa', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo B': [
            {'nombre': 'Canadá', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Bosnia y Herzegovina', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Catar', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Suiza', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo C': [
            {'nombre': 'Brasil', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Marruecos', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Haití', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Escocia', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo D': [
            {'nombre': 'Estados Unidos', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Paraguay', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Australia', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Turquía', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo E': [
            {'nombre': 'Alemania', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Curazao', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Costa de Marfil', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Ecuador', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo F': [
            {'nombre': 'Países Bajos', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Japón', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Suecia', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Túnez', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo G': [
            {'nombre': 'Bélgica', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Egipto', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Irán', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Nueva Zelanda', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo H': [
            {'nombre': 'España', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Cabo Verde', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Arabia Saudita', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Uruguay', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo I': [
            {'nombre': 'Francia', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Senegal', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Irak', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Noruega', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo J': [
            {'nombre': 'Argentina', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Argelia', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Austria', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Jordania', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo K': [
            {'nombre': 'Portugal', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'RD Congo', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Uzbekistán', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Colombia', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
        'Grupo L': [
            {'nombre': 'Inglaterra', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Croacia', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Ghana', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
            {'nombre': 'Panamá', 'ganados': 0, 'empatados': 0, 'perdidos': 0, 'puntos': 0},
        ],
    }
    # Ordenar cada grupo por puntos (descendente)
    for grupo, equipos in grupos.items():
        grupos[grupo] = sorted(equipos, key=lambda x: x['puntos'], reverse=True)

    return grupos

def actualizar_resultados(grupos, resultados):
    # Función que actualiza las estadísticas de los equipos según los partidos jugados

    def buscar_equipo(nombre):
        # Busca un equipo dentro de todos los grupos por su nombre
        for grupo, equipos in grupos.items():
            for equipo in equipos:
                if equipo['nombre'] == nombre:
                    return equipo
        return None  # Si no lo encuentra, devuelve None

    # Recorre cada partido de la lista resultados
    for equipo1, equipo2, goles1, goles2 in resultados:
        e1 = buscar_equipo(equipo1)  # Encuentra el diccionario del equipo1
        e2 = buscar_equipo(equipo2)  # Encuentra el diccionario del equipo2

        if e1 is None or e2 is None:
            # Si alguno no existe en los grupos, muestra advertencia y sigue con el siguiente partido
            print(f"⚠️ Equipo no encontrado: {equipo1} o {equipo2}")
            continue

        # Caso 1: Empate
        if goles1 == goles2:
            e1['empatados'] += 1
            e2['empatados'] += 1
            e1['puntos'] += 1
            e2['puntos'] += 1

        # Caso 2: Gana equipo1
        elif goles1 > goles2:
            e1['ganados'] += 1
            e2['perdidos'] += 1
            e1['puntos'] += 3

        # Caso 3: Gana equipo2
        else:
            e2['ganados'] += 1
            e1['perdidos'] += 1
            e2['puntos'] += 3

    # Después de actualizar todos los partidos, reordena cada grupo
    # Primero por puntos, y si hay empate, por número de victorias
    for grupo, equipos in grupos.items():
        grupos[grupo] = sorted(
            equipos,
            key=lambda x: (x['puntos'], x['ganados']),
            reverse=True
        )

    return grupos


# 🔹 Ejemplo de uso (solo se ejecuta si corres este archivo directamente)
if __name__ == "__main__":
    grupos = grupos_mund()  # Inicializa los grupos

    # Lista de partidos jugados (equipo1, equipo2, goles1, goles2)
    resultados = [
        ("México", "Sudáfrica", 2, 0),
        ("Canadá", "Bosnia y Herzegovina", 1, 1),
        ("Brasil", "Marruecos", 3, 1),
    ]

    # Actualiza las estadísticas con esos resultados
    grupos_actualizados = actualizar_resultados(grupos, resultados)

    # Imprime la tabla de cada grupo en consola
    for grupo, equipos in grupos_actualizados.items():
        print(f"{grupo}:")
        for e in equipos:
            print(f"  {e['nombre']} - {e['puntos']} pts (G:{e['ganados']} E:{e['empatados']} P:{e['perdidos']})")