import os
import unittest
from app.tools.diagram_tool import generate_diagram_from_schema

class TestDiagramTool(unittest.TestCase):
    def setUp(self):
        self.schema = {
            "title": "Test",
            "nodes": [
                {"id": "x", "type": "compute"},
                {"id": "y", "type": "database"}
            ],
            "edges": [{"from": "x", "to": "y"}]
        }

    def test_generate_diagram_file_created(self):
        path = generate_diagram_from_schema(self.schema)
        self.assertTrue(os.path.exists(path))
        os.remove(path)

    def test_missing_nodes_raises(self):
        with self.assertRaises(ValueError):
            generate_diagram_from_schema({"edges": []})

    def test_invalid_node_type(self):
        bad_schema = {
            "nodes": [{"id": "a", "type": "wrong"}],
            "edges": []
        }
        with self.assertRaises(ValueError):
            generate_diagram_from_schema(bad_schema)

if __name__ == "__main__":
    unittest.main()
