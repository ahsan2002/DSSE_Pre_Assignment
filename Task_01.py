from pydriller import Repository

# Input data
issue_ids = ["CAMEL-180", "CAMEL-321", "CAMEL-1818", "CAMEL-3214", "CAMEL-18065"]
repo_url = "https://github.com/apache/camel"

def calculate_metrics(repo_path, target_issues):
    total_commits = 0
    unique_files = set()
    total_dmm_score = 0.0

    print(f"Analyzing repository: {repo_path}...")

    # Traverse commits in the repository
    for commit in Repository(repo_path).traverse_commits():
        # Check if any issue ID is mentioned in the commit message
        if any(issue in commit.msg for issue in target_issues):
            total_commits += 1
            
            # 1. Track unique files (Added, Modified, Deleted)
            for m_file in commit.modified_files:
                unique_files.add(m_file.new_path or m_file.old_path)

            # 2. Calculate DMM Metrics
            # DMM is the average of unit size, complexity, and interfacing
            # Note: PyDriller may return None if the metric cannot be calculated for a commit
            dmm_unit_size = commit.dmm_unit_size or 0
            dmm_complexity = commit.dmm_unit_complexity or 0
            dmm_interfacing = commit.dmm_unit_interfacing or 0
            
            commit_dmm_avg = (dmm_unit_size + dmm_complexity + dmm_interfacing) / 3
            total_dmm_score += commit_dmm_avg

    # Final calculations
    if total_commits == 0:
        return "No commits found for the provided Issue IDs."

    avg_unique_files = len(unique_files) / total_commits
    avg_dmm_metrics = total_dmm_score / total_commits

    return {
        "Total Commits Found": total_commits,
        "Total Unique Files": len(unique_files),
        "Average Unique File Changes": round(avg_unique_files, 4),
        "Average DMM Metrics Score": round(avg_dmm_metrics, 4)
    }

# Execute and Print Results
results = calculate_metrics(repo_url, issue_ids)
for key, value in results.items():
    print(f"{key}: {value}")