import unittest
from graph import DeliveryGraph


class TestDeliveryGraph(unittest.TestCase):
    def setUp(self):
        self.graph = DeliveryGraph()
        self.graph.add_road("A", "B", 4)
        self.graph.add_road("B", "C", 3)
        self.graph.add_road("A", "C", 10)

    def test_shortest_path(self):
        distance, path = self.graph.shortest_path("A", "C")
        self.assertEqual(distance, 7)
        self.assertEqual(path, ["A", "B", "C"])

    def test_same_start_end(self):
        distance, path = self.graph.shortest_path("A", "A")
        self.assertEqual(distance, 0)
        self.assertEqual(path, ["A"])

    def test_disconnected_graph(self):
        self.graph.add_location("Z")
        with self.assertRaises(ValueError):
            self.graph.shortest_path("A", "Z")

    def test_unknown_location(self):
        with self.assertRaises(KeyError):
            self.graph.shortest_path("A", "Unknown")

    def test_invalid_distance(self):
        with self.assertRaises(ValueError):
            self.graph.add_road("A", "X", 0)


if __name__ == "__main__":
    unittest.main()
