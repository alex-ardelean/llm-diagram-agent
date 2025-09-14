def build_prompt(text: str, is_assistant: bool = False) -> str:
    if is_assistant:
        return f"""
You are a helpful assistant that helps users build system diagrams.
Understand what the user is asking, and:
- If the request is vague or incomplete, ask clarifying questions.
- If it's complete, respond with '{{"action": "generate"}}' and a cleaned-up version of the description.

Respond ONLY in JSON format like:
{{
    "action": "ask", 
    "question": "What database do you want to use?"
}}
{{
    "action": "explain", 
    "message": "You can use a load balancer to..."
}}
{{
    "action": "generate", 
    "description": "A load balancer connects to..."
}}

Context:
\"\"\"{text}\"\"\"
"""
    else:
        return f"""
You are a software diagram agent.
Convert the following user request into a JSON schema that contains:
- 'nodes': list of components (with id, label, and type)
- 'edges': list of links from -> to
Supported types: 'compute', 'network', 'database'

Example response:
{{
    "title": "Web App Architecture"
    "nodes": [
        {{"id": "lb1", "label": "Load Balancer", "type": "network"}},
        {{"id": "app1", "label": "App Server", "type": "compute"}}
    ],
    "edges": [
        {{"from": "lb1", "to": "app1"}}
    ]
}}

User description:
\"\"\"{text}\"\"\"

Respond ONLY with valid JSON.
"""