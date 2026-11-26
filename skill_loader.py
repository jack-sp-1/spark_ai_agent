from pathlib import Path
import re

SKILLS_DIR = Path(__file__).parent / "skills"

def discover_skills():

    skills = []

    for skill_file in SKILLS_DIR.glob("*/SKILL.md"):

        content = skill_file.read_text(encoding="utf-8")

        name_match = re.search(
            r"^name:\s*(.+)$",
            content,
            re.MULTILINE
        )

        description_match = re.search(
            r"^description:\s*(.+)$",
            content,
            re.MULTILINE
        )

        if not name_match or not description_match:
            continue

        name = name_match.group(1).strip()
        description = description_match.group(1).strip()

        skills.append({
            "name": name,
            "description": description,
            "path": skill_file
        })

    return skills


def load_skill(skill_name):

    skills = discover_skills()

    for skill in skills:

        if skill["name"] == skill_name:

            content = skill["path"].read_text(
                encoding="utf-8"
            )

            return content

    raise ValueError(f"Skill not found: {skill_name}")