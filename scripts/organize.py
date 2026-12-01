
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "Solutions"
README = ROOT / "README.md"
STATS_FILE = ROOT / "stats.json"
TOPICS_FILE = ROOT / "topics.json"


def read_text(path):
    if not path.exists():
        return ""

    data = path.read_bytes()

    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16")

    return data.decode("utf-8-sig")


def read_json(path):
    if not path.exists():
        return {}

    return json.loads(read_text(path))


# Load LeetHub statistics
leet_stats = read_json(STATS_FILE)
problem_data = leet_stats.get("leetcode", {}).get("shas", {})

# Load previously saved topics
topic_map = {
    slug: set(topics)
    for slug, topics in read_json(TOPICS_FILE).items()
}

# Initial topics for existing problems
topic_map.setdefault(
    "0001-two-sum",
    {"Array", "Hash Table"}
)

topic_map.setdefault(
    "0002-add-two-numbers",
    {"Linked List", "Math", "Recursion"}
)

# Extract topics from LeetHub README
content = read_text(README)

current_topic = None
inside_topics = False

for line in content.splitlines():

    heading = re.match(r"^(#{1,6})\s+(.+)", line)

    if heading:
        level = len(heading.group(1))
        name = heading.group(2).strip()

        if name.lower() == "leetcode topics":
            inside_topics = True
            current_topic = None

        elif inside_topics and level >= 2:
            current_topic = name

        else:
            inside_topics = False
            current_topic = None

    if inside_topics and current_topic:

        links = re.findall(
            r"\[([^\]]+)\]\(([^)]+)\)",
            line
        )

        for label, url in links:

            slug = url.rstrip("/").split("/")[-1]

            if re.match(r"^\d+-", slug):
                topic_map.setdefault(slug, set()).add(
                    current_topic
                )

# Collect all original LeetHub problems
folders = [
    folder for folder in ROOT.iterdir()
    if folder.is_dir()
    and re.match(r"^\d+-", folder.name)
    and list(folder.glob("*.java"))
]

folders.sort(
    key=lambda folder: int(folder.name.split("-")[0])
)

if not folders:
    print("No Java solutions found.")
    raise SystemExit(0)

# Rebuild generated Solutions directory
# Original LeetHub folders remain untouched
if DEST.exists():
    shutil.rmtree(DEST)

DEST.mkdir(parents=True, exist_ok=True)

problems = []

counts = {
    "Easy": 0,
    "Medium": 0,
    "Hard": 0,
    "Unknown": 0
}

# Organize every solved problem
for folder in folders:

    metadata = problem_data.get(folder.name, {})

    difficulty = str(
        metadata.get("difficulty", "Unknown")
    ).capitalize()

    if difficulty not in counts:
        difficulty = "Unknown"

    topics = sorted(
        topic_map.get(folder.name, set())
    )

    primary_topic = (
        topics[0] if topics else "Uncategorized"
    )

    topic_folder = re.sub(
        r"[^a-zA-Z0-9-]+",
        "-",
        primary_topic
    ).strip("-")

    destination = (
        DEST
        / difficulty
        / topic_folder
        / folder.name
    )

    shutil.copytree(folder, destination)

    counts[difficulty] += 1

    number, slug = folder.name.split("-", 1)

    problems.append({
        "number": int(number),
        "slug": folder.name,
        "title": slug.replace("-", " ").title(),
        "difficulty": difficulty,
        "topics": topics,
        "path": destination.relative_to(ROOT).as_posix()
    })

# Save topics permanently
TOPICS_FILE.write_text(
    json.dumps(
        {
            slug: sorted(topics)
            for slug, topics in sorted(topic_map.items())
        },
        indent=4
    ) + "\n",
    encoding="utf-8"
)

# Generate dynamic README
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
    "| :--- | ---: |"
]

for difficulty, count in counts.items():
    lines.append(f"| {difficulty} | {count} |")

lines.extend([
    f"| **Total** | **{len(problems)}** |",
    "",
    "## Solved Problems",
    "",
    "| # | Problem | Difficulty | Topics | Solution |",
    "| --- | --- | --- | --- | --- |"
])

for problem in problems:

    topics = ", ".join(problem["topics"])

    if not topics:
        topics = "Uncategorized"

    lines.append(
        f'| {problem["number"]} '
        f'| {problem["title"]} '
        f'| {problem["difficulty"]} '
        f'| {topics} '
        f'| [View Solution]({problem["path"]}) |'
    )

# Generate LeetHub-compatible topic section
lines.extend([
    "",
    "<!---LeetCode Topics Start-->",
    "## LeetCode Topics"
])

all_topics = sorted({
    topic
    for problem in problems
    for topic in problem["topics"]
})

for topic in all_topics:

    lines.extend([
        f"### {topic}",
        "|  |",
        "| ------- |"
    ])

    for problem in problems:

        if topic in problem["topics"]:

            slug = problem["slug"]

            lines.append(
                f"| [{slug}]({slug}) |"
            )

lines.extend([
    "<!---LeetCode Topics End-->",
    ""
])

README.write_text(
    "\n".join(lines),
    encoding="utf-8"
)

print("Repository organized successfully!")
print(f"Total problems: {len(problems)}")
print(f"Easy: {counts['Easy']}")
print(f"Medium: {counts['Medium']}")
print(f"Hard: {counts['Hard']}")
