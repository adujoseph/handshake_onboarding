import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    with open(REPORT_PATH) as f:
        return json.load(f)


def _expected():
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top_count = paths.most_common(1)[0][1]
    top_candidates = {p for p, c in paths.items() if c == top_count}
    return total, len(ips), top_candidates


def test_criterion_1_report_is_valid_json():
    """Verifies instruction.md criterion 1: report.json exists and is valid JSON."""
    report = _load_report()
    assert isinstance(report, dict)


def test_criterion_2_total_requests():
    """Verifies instruction.md criterion 2: total_requests matches the log line count."""
    report = _load_report()
    expected_total, _, _ = _expected()
    assert report.get("total_requests") == expected_total


def test_criterion_3_unique_ips():
    """Verifies instruction.md criterion 3: unique_ips matches distinct client IP count."""
    report = _load_report()
    _, expected_ips, _ = _expected()
    assert report.get("unique_ips") == expected_ips


def test_criterion_4_top_path():
    """Verifies instruction.md criterion 4: top_path is the most-requested path."""
    report = _load_report()
    _, _, expected_candidates = _expected()
    assert report.get("top_path") in expected_candidates