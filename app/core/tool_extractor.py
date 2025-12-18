TOOLS = {
    "aws", "databricks", "linux", "airflow", "kafka",
    "spark", "docker", "kubernetes"
}

def extract_tools(text: str) -> set:
    text = text.lower()
    return {tool for tool in TOOLS if tool in text}

