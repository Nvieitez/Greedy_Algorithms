# -------------------------------------------------------------------------------------------------
#   
#   # Main:
#   Esta clase contendrá todos los datos necesarios para el algoritmo, siendo estos, las estaciones
#   de radio que queremos cubrir, el total de todas las estaciones y la llamada al propio algoritmo
#
#   Fecha: 16 de diciembre del 2026
#   Autor: Nicolás Viéitez Domínguez
#   Versión: 1.0
#
# --------------------------------------------------------------------------------------------------

# Importamos el algoritmo desde la clase "set_covering"
from set_covering import greedy_set_cover

# Creamos la función "main"
def main():

    # Definimos las estaciones que queremos cubrir (NOTA: usamos set para evitar duplicados)
    states_needed = {
        "mt", "wa", "or", "id",
        "nv", "ut", "ca", "az"
    }

    # Definimos el total de todas las estaciones de radio
    stations = {
        "kone": {"id", "nv", "ut"},
        "ktwo": {"wa", "id", "mt"},
        "kthree": {"or", "nv", "ca"},
        "kfour": {"nv", "ut"},
        "kfive": {"ca", "az"}
    }

    # Llamamos al algoritmo Greedy y le proporcionamos los datos necesarios de cada estación
    final_stations = greedy_set_cover(
        states_needed,
        stations
    )

    # Mostramos por pantalla los resultados obtenidos.
    print("\nPROBLEMA DE COBERTURA DE CONJUNTOS")
    print("==================================")

    print("\nEstaciones seleccionadas:")

    # Recorremos las estaciones seleccionadas y las mostramos
    for station in sorted(final_stations):
        print(f"- {station}")

    # Mostramos el número total de estaciones seleccionadas.
    print("\nTotal de estaciones seleccionadas:", len(final_stations))


# Comprobamos que el archivo se está ejecutando directamente.
if __name__ == "__main__":
    main()
