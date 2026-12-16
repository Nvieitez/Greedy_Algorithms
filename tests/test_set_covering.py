# -------------------------------------------------------------------------------------------------
#   
#   # test_set_covering:
#   Esta clase es la encargada de realizar los test del algoritmo mediante el uso de unittest
#
#   Fecha: 16 de diciembre del 2026
#   Autor: Nicolás Viéitez Domínguez
#   Versión: 1.0
#
# --------------------------------------------------------------------------------------------------

# Imports
import unittest
import sys
from pathlib import Path

# Añadimos la raíz del proyecto al path para que el paquete `src` sea localizable.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# Importamos el algoritmo
from src.set_covering import greedy_set_cover

# Creamos la clase de los test
class TestGreedySetCover(unittest.TestCase):

    # Preparamos una definición "setUp" que se iniciará antes de cada test
    def setUp(self):

        # Estados que queremos cubrir.
        self.states_needed = {
            "mt", "wa", "or", "id",
            "nv", "ut", "ca", "az"
        }

        # Estaciones disponibles y estados que cubre cada una.
        self.stations = {
            "kone": {"id", "nv", "ut"},
            "ktwo": {"wa", "id", "mt"},
            "kthree": {"or", "nv", "ca"},
            "kfour": {"nv", "ut"},
            "kfive": {"ca", "az"}
        }

    # Creamos un test que compruebe si se han cubierto todos los estados necesarios
    def test_all_states_are_covered(self):
        
        # Ejecutamos el algoritmo.
        result = greedy_set_cover(
            self.states_needed,
            self.stations
        )

        # Creamos un conjunto para almacenar los estados cubiertos.
        covered_states = set()

        # Recorremos las estaciones seleccionadas.
        for station in result:

            # Añadimos los estados cubiertos por cada estación.
            covered_states.update(self.stations[station])

        # Comprobamos que todos los estados necesarios estén incluidos
        self.assertTrue(
            self.states_needed.issubset(covered_states)
        )

    # Creamos un test que compruebe si el algoritmo coge las 4 estaciones como en el libros
    def test_number_of_stations(self):

        # Ejecutamos el algoritmo.
        result = greedy_set_cover(
            self.states_needed,
            self.stations
        )

        # Comprobamos que se han seleccionado cuatro estaciones.
        self.assertEqual(len(result), 4)

    # Creamos un test que pruebe una situación imposible y salte un error
    def test_impossible_coverage(self):

        # Creamos el escenario imposible
        stations = {
            "station1": {"wa", "or"}
        }

        # Comprobamos que se lanza una excepción ValueError.
        with self.assertRaises(ValueError):

            greedy_set_cover(
                {"wa", "or", "ca"},
                stations
            )

# Ejecutamos las pruebas si este archivo se ejecuta directamente.
if __name__ == "__main__":
    unittest.main()
