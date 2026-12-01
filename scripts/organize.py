
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "Solutions"

problems = []
stats = {"Easy": 0, "Medium": 0, "Hard": 0, "Unknown": 0}

readme = ROOT / "README.md"
content = readme.read_text(encoding="utf-8") if readme.exists() else ""

# Read topic information from LeetHub README
topic_map = {}
current_topic = None

for line in content.splitlines():
    heading = re.match(r"^#{2,6}\s+(.+)", line)

    if heading:
        current_topic = heading.group(1).strip()

    if current_topic:
        links = re.findall(
            r"\[([^\]]+)\]\(([^)]+)\)", line
        )

        for label, url in links:
            slug = url.rstrip("/").split("/")[-1]

            if re.match(r"^\d+-", slug):
                topic_map.setdefault(slug, set()).add(
                    current_topic
                )

# Organize LeetHub problem folders
for folder in sorted(ROOT.iterdir()):

    if not folder.is_dir():
        continue

    if not re.match(r"^\d+-", folder.name):
        continue

    java_files = list(folder.glob("*.java"))

    if not java_files:
        continue

    problem_readme = folder / "README.md"

    description = (
        problem_readme.read_text(encoding="utf-8")
        if problem_readme.exists()
        else ""
    )

    match = re.search(
        r"\b(Easy|Medium|Hard)\b",
        description,
        re.IGNORECASE
    )

    difficulty = (
        match.group(1).capitalize()
        if match else "Unknown"
    )

    topics = sorted(
        topic_map.get(folder.name, {"Uncategorized"})
    )

    # Use one primary topic to avoid duplicate copies
    topic = topics[0]

    topic_folder = re.sub(
        r"[^a-zA-Z0-9-]+", "-", topic
    ).strip("-") or "Uncategorized"

    destination = (
        DEST / difficulty / topic_folder / folder.name
    )

    destination.mkdir(parents=True, exist_ok=True)

    shutil.copytree(
        folder,
        destination,
        dirs_exist_ok=True
    )

    stats[difficulty] += 1

    number, slug = folder.name.split("-", 1)
    title = slug.replace("-", " ").title()

    problems.append({
        "number": int(number),
        "title": title,
        "difficulty": difficulty,
        "topics": ", ".join(topics),
        "path": destination.relative_to(ROOT).as_posix()
    })

# Generate professional README section
lines = [
    "# Data Structures & Algorithms in Java",
    "",
    "Java solutions for LeetCode and coding interviews.",
    "",
    "![Java](https://img.shields.io/badge/Language-Java-orange)",
    "![LeetCode](https://img.shields.io/badge/Platform-LeetCode-yellow)",
    "",
    "## Problem Solving Statistics",
    "",
    "| Difficulty | Solved |",
    "| --- | ---: |",
    f"| Easy | {stats['Easy']} |",
    f"| Medium | {stats['Medium']} |",
    f"| Hard | {stats['Hard']} |",
    f"| Unknown | {stats['Unknown']} |",
    f"| **Total** | **{len(problems)}** |",
    "",
    "## Solved Problems",
    "",
    "| # | Problem | Difficulty | Topics | Solution |",
    "| --- | --- | --- | --- | --- |"
]

for p in sorted(problems, key=lambda x: x["number"]):
    lines.append(
        f"| {p['number']} | {p['title']} | "
        f"{p['difficulty']} | {p['topics']} | "
        f"[View Solution]({p['path']}) |"
    )

lines.extend([
    "",
    "## Technologies Used",
    "",
    "- Java",
    "- LeetCode",
    "- GitHub Actions",
    "- LeetHub v2",
    "",
    "> Keep learning. Keep solving.",
    ""
])

start = "<!-- DSA-AUTO-START -->"
end = "<!-- DSA-AUTO-END -->"

section = start + "\n" + "\n".join(lines) + "\n" + end

# Preserve existing LeetHub README content
if start in content and end in content:
    content = re.sub(
        re.escape(start) + r".*?" + re.escape(end),
        lambda _: section,
        content,
        flags=re.DOTALL
    )
else:
    content = section + "\n\n" + content

readme.write_text(content, encoding="utf-8")

print("Repository organized successfully!")
print(f"Total problems: {len(problems)}")
