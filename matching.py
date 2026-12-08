
# This function provides a list of skills that they can be compared for matching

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



# This funciton provides calculation for matching

def calulate_match(student_skills, target_skills):
    """
    Match-Score between Student-skills and expected skills from company or job

    """
    student_map = _extract_skill_names(student_skills)
    target_map = _extract_skill_names(target_skills)

    total_count = len(target_map)

    # prevent not to divide by zero, if there is no matching 
    if total_count == 0:
        return{
            "score": 0,
            "matched_skills": [],
            "missing_skills": [],
            "machted_count": 0,
            "total_count": 0,
        }

    # set intersection of skills 
    machted_keys = set(student_map.keys()) & set(target_map.keys())
    # set differece finds missing skills
    matching_key = set(target_map.keys()) - set(student_map.keys())

    # machted_keys only contains lowercase keys, need to be retrieved its original, with capitalization.
    machted_skills = sorted(target_map[key] for key in matched_keys)
    missing_skills = sorted(target_map[key] for key in missing_keys)

    # match count and will be converted into a percentage (rounded)
    matched_count = len(matched_skills)
    score = round((machted_count / total_count) * 100)

    return {
        "score": score,
        "matched_skills": machted_skills,
        "missing_skills": missing_skills,
        "machted_count": matched_count,
        "total_count": total_count,
    }


def rank_companies(companies, student_skills, only_matching=False):
    """
    
    """