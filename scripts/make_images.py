#!/usr/bin/env python3
"""
Draws the pictures of the profile page into assets/. Stdlib only.

The badges used to come from img.shields.io and often did not load on GitHub.
Pictures inside this repository always load.
"""
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SANS = "Segoe UI, Helvetica, Arial, sans-serif"
MONO = "Cascadia Code, Fira Code, JetBrains Mono, Consolas, monospace"

AI, ML, DATA, CLOUD, PLAN, BASE = "#0F766E", "#9D3F68", "#6D28D9", "#1D4ED8", "#B45309", "#475569"

SKILLS = {
    AI: ["RAG", "AI agents", "MCP", "Prompt versioning", "LLM evaluation", "Embeddings", "Ollama", "Chroma"],
    ML: ["Python", "scikit-learn", "TensorFlow", "PyTorch", "Autoencoders", "GAIN and VAE", "Pandas", "NumPy",
         "MLflow", "OpenCV"],
    DATA: ["SQL", "FastAPI", "Flask", "Streamlit", "pytest", "PostgreSQL", "SQLite", "MySQL", "SQL Server",
           "MongoDB", "Power BI"],
    CLOUD: ["Azure", "Terraform", "Docker", "GitHub Actions", "Kubernetes", "Helm", "AWS", "Google Cloud", "Bicep",
            "Ansible", "Grafana", "Prometheus", "Jenkins", "GitLab CI"],
    PLAN: ["Project planning", "Work breakdown", "Gantt schedule", "Risk management", "Change management",
           "Stakeholders"],
}

# file name: (left text, right text, colour of the right side)
BADGES = {
    "website": ("Website", "rubak714.github.io", AI),
    "linkedin": ("LinkedIn", "rubkp110", "#0A66C2"),
    "scholar": ("Google Scholar", "2 publications", ML),
    "credly": ("Credly", "verified badges", "#C2410C"),
    "tryhackme": ("TryHackMe", "Birdybird00", BASE),
    "az-104": ("AZ-104", "Aug 2026", CLOUD),
    "terraform-associate": ("Terraform Associate", "Jun 2026", DATA),
    "az-900": ("AZ-900", "May 2026", CLOUD),
}


def slug(text):
    return text.lower().replace(" ", "-")


def width(text):
    """Rough width of bold 13 px text. A little too wide is better than cut off."""
    return round(sum(4.5 if c in "iljtfrI.-1 " else 11 if c in "mwMW" else 8.3 for c in text)) + 20


def badge(left, right, colour):
    a, b = width(left), width(right) if right else 0
    split = f'<path d="M{a} 0H{a + b - 5}a5 5 0 0 1 5 5V21a5 5 0 0 1-5 5H{a}z" fill="{colour}"/>' if right else ""
    label = f'<text x="{a + b / 2}" y="18">{escape(right)}</text>' if right else ""
    title = f"{left}: {right}" if right else left
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{a + b}" height="26" role="img" font-family="{SANS}" '
        f'font-size="13" font-weight="700" text-anchor="middle" fill="#fff">\n<title>{escape(title)}</title>\n'
        f'<rect width="{a + b}" height="26" rx="5" fill="{"#1F2937" if right else colour}"/>{split}\n'
        f'<text x="{a / 2}" y="18">{escape(left)}</text>{label}\n</svg>\n'
    )


TERMINAL = [
    ("$", "whoami"),
    ("name", "Rubaiya Kabir Pranti", "#E6F1FA"),
    ("goal", "open to AI, data, cloud, operations and project roles", "#5EEAD4"),
    ("degree", "M.Sc. Communication Systems and Networks, TH Köln, 1.7", "#F5C842"),
    ("thesis", "seven ways to repair missing data with ML, grade 1.5", "#F5C842"),
    ("papers", "2 peer-reviewed: Elsevier 2025, VIMS workshop 2024", "#F5C842"),
    ("$", "cat skills.txt"),
    ("1 ai", "RAG · agents · MCP · evaluation of language models", "#7AB8E8"),
    ("2 ml", "scikit-learn · TensorFlow · PyTorch · autoencoders", "#7AB8E8"),
    ("3 data", "Python · SQL · Pandas · FastAPI · pytest", "#7AB8E8"),
    ("4 cloud", "Azure (AZ-104) · Terraform (certified) · Docker", "#7AB8E8"),
    ("5 plan", "work packages · schedule · risks · stakeholders", "#7AB8E8"),
    ("$", "./ready_to_start.sh"),
]


def terminal():
    y, rows = 74, []
    for i, line in enumerate(TERMINAL):
        if line[0] == "$":
            y += 8 if i else 0
            text = f'<tspan fill="#4A90D4">$</tspan><tspan dx="9" fill="#E6F1FA">{escape(line[1])}</tspan>'
            rows.append(f'<text x="22" y="{y}" font-size="16" font-weight="700">{text}</text>')
        else:
            rows.append(
                f'<text x="36" y="{y}" font-size="14.5" fill="#8AA0B8">{line[0]}</text>'
                f'<text x="124" y="{y}" font-size="14.5" font-weight="700" fill="{line[2]}">{escape(line[1])}</text>'
            )
        y += 25
    dots = "".join(f'<circle cx="{22 + 18 * i}" cy="21" r="5" fill="{c}"/>'
                   for i, c in enumerate(["#C07898", "#D4905A", "#5AB4A0"]))
    alt = "; ".join(line[1] for line in TERMINAL if line[0] != "$")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {y}" width="720" height="{y}" role="img" '
        f'font-family="{MONO}">\n<title>{escape(alt)}</title>\n'
        f'<rect x=".5" y=".5" width="719" height="{y - 1}" rx="10" fill="#0B1018" stroke="#24344A"/>\n'
        f'<path d="M1 42V11A10 10 0 0 1 11 1H709A10 10 0 0 1 719 11V42z" fill="#111C2A"/>'
        f'<path d="M1 42H719" stroke="#4A90D4"/>{dots}\n'
        f'<text x="92" y="26" font-size="12.5" font-weight="700" fill="#7AB8E8">rubak714 ~ bash</text>'
        f'<text x="700" y="26" text-anchor="end" font-size="12.5" fill="#8AA0B8">Bonn, Germany</text>\n'
        + "\n".join(rows) + "\n</svg>\n"
    )


def main():
    for folder in ("badges", "skills"):
        (ASSETS / folder).mkdir(parents=True, exist_ok=True)
    for name, parts in BADGES.items():
        (ASSETS / "badges" / f"{name}.svg").write_text(badge(*parts), encoding="utf-8")
    for colour, names in SKILLS.items():
        for name in names:
            (ASSETS / "skills" / f"{slug(name)}.svg").write_text(badge(name, "", colour), encoding="utf-8")
    (ASSETS / "terminal.svg").write_text(terminal(), encoding="utf-8")


if __name__ == "__main__":
    main()
