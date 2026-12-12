
# This function provides a list of skills that they can be compared for matching

def _extract_skill_names(skills):
    """
    Works with both SQLAlchemy Skill objekct (.name) and plain string like 11["Python", "SQL"]

    """

    normalized = {}
    for skill in skills or []:
        raw_name = skill.name if hasattr(skill, "name") else str(skill)
        clean_name = raw_name.strip()
        if clean_name:
            normalized[clean_name.lower()] = clean_name
    return normalized



# This funciton provides calculation for matching

def calculate_match(student_skills, target_skills):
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
            "matched_count": 0,
            "total_count": 0,
        }

    # set intersection of skills 
    matched_keys = set(student_map.keys()) & set(target_map.keys())
    # set difference finds missing skills
    missing_keys = set(target_map.keys()) - set(student_map.keys())

    # matched_keys only contains lowercase keys, so rewirte original captalization
    matched_skills = sorted(target_map[key] for key in matched_keys)
    missing_skills = sorted(target_map[key] for key in missing_keys)

    # count matches and covert into a rounded percentage
    matched_count = len(matched_skills)
    score = round((matched_count / total_count) * 100)

    return {
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "matched_count": matched_count,
        "total_count": total_count,
    }


# sorting the companies by match score (hightest first)
def rank_companies(companies, student_skills, only_matching=False):
    """
    Score, optionally filter, and rank companies for the discovery page.
    """
    ranked = []
    # Calculate match percentage and skill for the company
    for company in companies:
        match = calculate_match(student_skills, company.skills)

        # Skip companies with 0% overlap when the "only matching" filter is on
        if only_matching and match["score"] == 0:
            continue
        # Count how many active working-student jobs the company currently offers
        active_jobs_count = sum(1 for job in company.jobs if job.is_active)

        # Bundle the company object with match data
        ranked.append({
            "company": company,
            "match": match,
            "active_jobs_count": active_jobs_count,
        })

        # Sort Using 3-Level priority tuple 
        # 1. score: hightest percentage first
        # 2. active_job_count: tie-breaker -> more open jobs will be ranked higher
        # 3. company.name.lower(): alphabtical order
    ranked.sort(
         key=lambda item: (
             -item["match"]["score"],
             -item["active_jobs_count"],
             item["company"].name.lower(),
            )
        )
    return ranked

def rank_jobs(jobs, student_skills):
     """
      Score and rank active job posting for a company detail page.
     """
     ranked = []

     for job in jobs:
         # Skip expired or deactivated job postings
        if not job.is_active:
            continue

          # compare against the specific job's skills
        match = calculate_match(student_skills, job.skills)
        ranked.append({
        "job": job,
        "match": match,
        })

     # Sort by heigest job match score first, then alphabetically by job title
     ranked.sort(
    key=lambda item:(
         -item["match"]["score"],
         item["job"].title.lower(),
             )
         )
     return ranked

        
1