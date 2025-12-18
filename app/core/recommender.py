RECOMMENDATION_MAP = {
    "ci/cd": "Add CI/CD experience (Jenkins, GitHub Actions, GitLab CI)",
    "airflow": "Include Airflow DAG development or orchestration examples",
    "kafka": "Mention Kafka-based streaming or messaging projects",
    "linux": "Add Linux shell scripting or server management experience",
    "etl": "Highlight ETL pipeline design, optimization, and ownership",
    "aws": "Specify AWS services used (S3, EC2, Lambda, Redshift)",
    "databricks": "Mention Databricks notebooks, jobs, and Spark optimization",
    "python": "Add Python scripting, automation, or data processing examples",
    "sql": "Include complex SQL queries, performance tuning, and joins"
}

def generate_recommendations(missing_skills: set) -> list:
    recommendations = []

    for skill in missing_skills:
        if skill in RECOMMENDATION_MAP:
            recommendations.append(RECOMMENDATION_MAP[skill])

    if not recommendations:
        recommendations.append(
            "Your resume already matches the core job requirements well."
        )

    return recommendations

