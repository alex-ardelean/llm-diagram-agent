import os
import uuid
from typing import Dict

from diagrams import Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS

NODE_TYPE_MAP = {
    "compute": EC2,
    "network": ELB,
    "database": RDS,
}

def generate_diagram_from_schema(schema: Dict, filename_prefix: str = "diagram") -> str:
    if "nodes" not in schema or "edges" not in schema:
        raise ValueError("Schema must include 'nodes' and 'edges'.")

    title = schema.get("title")
    if not title:
        node_types = set(node.get("type", "unknown") for node in schema["nodes"])
        title = "Diagram: " + ", ".join(sorted(node_types)).title()

    project_root = os.path.dirname(os.path.abspath(__file__))
    temp_dir = os.path.join(project_root, "..", "temp")
    os.makedirs(temp_dir, exist_ok=True)

    filename = f"{filename_prefix}_{uuid.uuid4().hex[:8]}"
    diagram_path = os.path.join(temp_dir, filename)
    output_file = f"{diagram_path}.png"
    node_registry = {}

    with Diagram(title, show=False, filename=diagram_path, outformat="png"):
        for node in schema["nodes"]:
            node_id = node["id"]
            node_type = node.get("type")
            node_label = node.get("label", node_id)

            if node_type not in NODE_TYPE_MAP:
                raise ValueError(f"Unsupported node type: {node_type}")

            node_class = NODE_TYPE_MAP[node_type]
            node_registry[node_id] = node_class(node_label)

        for edge in schema["edges"]:
            source = edge["from"]
            target = edge["to"]

            if source not in node_registry or target not in node_registry:
                raise ValueError(f"Edge references undefined node: {source} -> {target}")

            node_registry[source] >> node_registry[target]

    return output_file
