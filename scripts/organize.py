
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
# Remove previously generated README section
content = re.sub(
    r"<!-- DSA-AUTO-START -->.*?<!-- DSA-AUTO-END -->",
    "",
    content,
    flags=re.DOTALL
).strip()

readme.write_text(content + "\n", encoding="utf-8")

print("Repository organized successfully!")
print(f"Total problems: {len(problems)}")