import unittest
from graph import DeliveryGraph
from scheduler import DeliveryScheduler


class TestScheduler(unittest.TestCase):
    def setUp(self):
        self.graph = DeliveryGraph()
        self.graph.add_road("Depot", "A", 3)
        self.graph.add_road("A", "B", 2)
        self.graph.add_road("Depot", "B", 8)
        self.scheduler = DeliveryScheduler(self.graph, "Depot", 30)

    def test_schedule_all_deliveries(self):
        jobs = [
            {"id":"1","location":"A","deadline":30,"service_time":2},
            {"id":"2","location":"B","deadline":50,"service_time":2}
        ]
        result = self.scheduler.create_schedule(jobs)
        self.assertEqual(len(result["stops"]), 2)
        self.assertEqual(result["on_time"], 2)

    def test_empty_schedule(self):
        result = self.scheduler.create_schedule([])
        self.assertEqual(result["route"], ["Depot"])
        self.assertEqual(result["total_distance"], 0)


if __name__ == "__main__":
    unittest.main()
