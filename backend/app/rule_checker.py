def check_known_patterns(logs: str) -> list[str]:
    findings = []
    lower_logs = logs.lower()

    if "502" in lower_logs or "bad gateway" in lower_logs:
        findings.append(
            "Detected 502/Bad Gateway pattern: possible upstream container failure, wrong upstream host, or backend port mismatch."
        )

    if "504" in lower_logs or "gateway timeout" in lower_logs:
        findings.append(
            "Detected 504/Gateway Timeout pattern: possible slow backend response, timeout misconfiguration, or blocked upstream service."
        )

    if "connection refused" in lower_logs or "connect() failed" in lower_logs:
        findings.append(
            "Detected connection refused pattern: backend service may be down, not listening on the expected port, or unreachable from Nginx."
        )

    if "no resolver defined" in lower_logs:
        findings.append(
            "Detected Nginx resolver issue: dynamic upstream DNS resolution may require resolver 127.0.0.11 inside Docker."
        )

    if "404" in lower_logs or "not found" in lower_logs:
        findings.append(
            "Detected 404/Not Found pattern: possible route mismatch, incorrect domain mapping, missing frontend route, or wrong proxy target."
        )

    if "address already in use" in lower_logs or "port is already allocated" in lower_logs:
        findings.append(
            "Detected port conflict: another process or container may already be using the required port."
        )

    if "restart" in lower_logs or "exited" in lower_logs or "crash" in lower_logs:
        findings.append(
            "Detected container restart/crash indicators: check application logs, environment variables, startup command, and dependency availability."
        )

    if "permission denied" in lower_logs:
        findings.append(
            "Detected permission denied pattern: possible file permission, volume mount, or user privilege issue."
        )

    if "mongo" in lower_logs and ("failed" in lower_logs or "connection" in lower_logs):
        findings.append(
            "Detected MongoDB connection issue: verify MONGO_URI, authSource, database user, Docker network, and database availability."
        )

    if ".env" in lower_logs or "/.git" in lower_logs or "wp-login" in lower_logs or "xmlrpc" in lower_logs:
        findings.append(
            "Detected suspicious path probing: possible bot/scanner activity. Review IP frequency, rate limits, and blocked paths."
        )

    if not findings:
        findings.append(
            "No high-confidence rule-based pattern detected. AI analysis will inspect the logs for probable causes."
        )

    return findings