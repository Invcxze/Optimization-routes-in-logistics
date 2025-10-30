import unittest
from math import sqrt


# В реальной системе здесь должен быть вызов основного алгоритма логистики.
def optimize_routes(vehicles, destinations, time_limit=None, distance_limit=None):
    if vehicles < 1:
        raise ValueError("Количество транспортных средств должно быть больше нуля")
    if not destinations:
        raise ValueError("Список пунктов назначения не может быть пустым")

    routes = [[] for _ in range(vehicles)]
    for i, dest in enumerate(destinations):
        routes[i % vehicles].append(dest)

    total_distance = sum(sqrt(x**2 + y**2) for route in routes for (x, y) in route)

    if distance_limit and total_distance > distance_limit:
        raise ValueError("Превышено ограничение по расстоянию")

    if time_limit and len(destinations) / vehicles > time_limit:
        raise TimeoutError("Превышено ограничение по времени")

    return routes


class TestBlackBoxOptimization(unittest.TestCase):
    def test_minimum_input(self):
        """Проверка корректности при минимальных входных данных"""
        result = optimize_routes(vehicles=1, destinations=[(1, 2)])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], [(1, 2)])

    def test_multiple_vehicles(self):
        """Проверка распределения маршрутов между несколькими транспортами"""
        destinations = [(1, 1), (2, 2), (3, 3), (4, 4)]
        result = optimize_routes(vehicles=2, destinations=destinations)
        self.assertEqual(len(result), 2)
        self.assertTrue(all(isinstance(route, list) for route in result))

    def test_empty_destinations(self):
        """Проверка реакции на отсутствие пунктов назначения"""
        with self.assertRaises(ValueError):
            optimize_routes(vehicles=2, destinations=[])

    def test_distance_limit(self):
        """Проверка соблюдения ограничения по расстоянию"""
        destinations = [(100, 100), (200, 200)]
        with self.assertRaises(ValueError):
            optimize_routes(vehicles=1, destinations=destinations, distance_limit=100)

    def test_time_limit(self):
        """Проверка ограничения по времени"""
        destinations = [(i, i) for i in range(10)]
        with self.assertRaises(TimeoutError):
            optimize_routes(vehicles=1, destinations=destinations, time_limit=5)


class TestWhiteBoxOptimization(unittest.TestCase):
    def test_route_distribution_logic(self):
        """Проверка распределения пунктов назначения по транспортам"""
        destinations = [(1, 0), (2, 0), (3, 0)]
        result = optimize_routes(vehicles=2, destinations=destinations)
        self.assertTrue(abs(len(result[0]) - len(result[1])) <= 1)

    def test_internal_exceptions(self):
        """Проверка обработки исключений внутри алгоритма"""
        with self.assertRaises(ValueError):
            optimize_routes(vehicles=0, destinations=[(1, 2)])

    def test_total_distance_computation(self):
        """Проверка корректности вычисления суммарного расстояния"""
        destinations = [(3, 4)]  # расстояние = 5
        result = optimize_routes(vehicles=1, destinations=destinations, distance_limit=10)
        self.assertEqual(result[0], [(3, 4)])


if __name__ == "__main__":
    unittest.main()
