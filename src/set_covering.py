
# -------------------------------------------------------------------------------------------------
#   
#   # set_covering:
#   Implementamos un "Greedy Algorithm" para resolver un problema de covertura, también conocido
#   como "Set Covering Problem", siendo el objetivo optimizar la selección de emisoras de radio 
#   para que una sola canción pueda cubrir todos los estados posibles.
#
#   En esta clase vamos a crear una función "greedy_set_cover" que reciba los parametros:
#       - states_needed: siendo el conjunto de estados que queremos cubrir
#       - stations: el propio diccionario que contiene las estaciones a cubrir
#
#   Esta función devuelve:
#       - final_stations: que es el conjunto de estaciones seleccionadas.
#
#   Fecha: 16 de diciembre del 2026
#   Autor: Nicolás Viéitez Domínguez
#   Versión: 1.0
#
# --------------------------------------------------------------------------------------------------

# Creamos la función "greedy_set_cover"
def greedy_set_cover(states_needed, stations):

    # Creamos una copia de los estados originales para no modificarlos.
    states_needed = set(states_needed)

    # Creamos un conjunto vacío que se encargará de recoger las estaciones seleccionadas
    final_stations = set()

    # Mientras haya estados pendientes, continuaremos la busqueda
    while states_needed:

        # Determinamos que ninguna estación será la mejor al principio de cada iteración
        best_station = None

        # Guardaremos los estados que cubre la mejor estación encontrada.
        states_covered = set()

        # Recorremos todas las estaciones disponibles.
        for station, states in stations.items():

            # Calculamos la intersección entre los estados pendientes y los estados actuales
            covered = states_needed & states

            # Comprobamos si la estación actual cubre más estados que la mejor actual
            if len(covered) > len(states_covered):

                # Si es mejor, actualizamos la estación seleccionada.
                best_station = station

                # Guardamos los estados que cubre esta estación.
                states_covered = covered

        # Si no encontramos ninguna estación, no podremos completar la cobertura.
        if best_station is None:
            raise ValueError(
                "No es posible cubrir todos los estados necesarios."
            )

        # Añadimos la mejor estación encontrada al conjunto final.
        final_stations.add(best_station)

        # Eliminamos de los estados pendientes aquellos que ya han quedado cubiertos
        states_needed -= states_covered

    # Cuando todos los estados estén cubiertos, devolvemos el conjunto recogido
    return final_stations
