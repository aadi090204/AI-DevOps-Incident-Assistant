import google.generativeai as genai

from app.config import GEMINI_API_KEY, GEMINI_MODEL_NAME
from app.rule_checker import check_known_patterns


if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)


def build_incident_prompt(incident_type: str, logs: str, rule_based_findings: list[str]) -> str:
    findings_text = "\n".join(f"- {finding}" for finding in rule_based_findings)

    return f"""
You are an experienced DevOps incident response assistant.

Analyze the provided logs and incident details.

Rules:
1. Be practical and specific.
2. Do not invent facts that are not supported by the logs.
3. Prefer safe read-only debugging commands first.
4. Do not suggest destructive commands such as deleting volumes, pruning Docker resources, dropping databases, or restarting all services unless clearly marked as risky and requiring approval.
5. Explain the likely root cause in beginner-friendly but technically correct language.
6. If the logs are insufficient, clearly say what additional logs or commands are needed.
7. Keep the response structured and useful for a junior DevOps engineer.

Incident Type Selected by User:
{incident_type}

Rule-Based Findings:
{findings_text}

Logs / Incident Notes:
{logs}

Return the answer in this exact format:

1. Incident Summary:
Briefly explain what appears to be happening.

2. Severity:
Classify as Low, Medium, High, or Critical, and explain why.

3. Most Likely Root Cause:
Explain the most probable cause based on the logs.

4. Evidence From Logs:
List the specific log lines or patterns that support the diagnosis.

5. Safe Debugging Commands:
Give safe commands to inspect the issue. Prefer commands like docker ps, docker logs, docker inspect, nginx -T, curl, netstat/ss, and journalctl.

6. Step-by-Step Resolution Checklist:
Give practical steps to resolve the issue.

7. Prevention Recommendations:
Suggest monitoring, configuration, deployment, or documentation improvements to prevent recurrence.

8. Additional Information Needed:
Mention what extra data would improve the diagnosis.
"""


def analyze_incident(incident_type: str, logs: str) -> dict:
    rule_based_findings = check_known_patterns(logs)

    if not GEMINI_API_KEY:
        return {
            "analysis": (
                "Gemini API key is missing. Please add GEMINI_API_KEY in the .env file.\n\n"
                "Rule-based findings:\n"
                + "\n".join(f"- {finding}" for finding in rule_based_findings)
            ),
            "rule_based_findings": rule_based_findings
        }

    prompt = build_incident_prompt(
        incident_type=incident_type,
        logs=logs,
        rule_based_findings=rule_based_findings
    )

    try:
        model = genai.GenerativeModel(GEMINI_MODEL_NAME)
        response = model.generate_content(prompt)

        return {
            "analysis": response.text,
            "rule_based_findings": rule_based_findings
        }

    except Exception as error:
        return {
            "analysis": (
                f"Gemini API error with model '{GEMINI_MODEL_NAME}': {str(error)}\n\n"
                "Rule-based findings:\n"
                + "\n".join(f"- {finding}" for finding in rule_based_findings)
            ),
            "rule_based_findings": rule_based_findings
        }