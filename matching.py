
# This fuction provides a list of skills that they can be compared for matching

def _extract_skill_names(skills):
    """
    ["Python", "SQL"]

    """

    normalized = {}
    for skill in skills or []:
        raw_name = skill.name if hasattr(skill, "name") else str(skill)
        clean_name = raw_name.strip()
        if clean_name:
            normalized[clean_name.lower()] = clean_name
    return normalized



