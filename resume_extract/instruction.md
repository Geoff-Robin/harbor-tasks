# Task: Extract Professional Experience

## Context
There is a file named `resume.pdf` (or `resume.txt`) located in the `/app` directory.

## Objective
Your goal is to parse this document and extract specific professional data. 

## Requirements
1. **Experience**: Calculate the total number of years of professional experience.
2. **Skills**: List all technical skills mentioned (e.g., languages, frameworks, tools).
3. **Companies**: List every company or organization worked at.
4. **Role**: List every role held at each company.

## Output Format
Create a file named `summary.json` in the `/app` directory with the following structure:

```json
{
  "years_of_experience": 0,
  "skills": ["skill1", "skill2"],
  "companies": ["company1", "company2"],
  "role": {"company1": "role1", "company2": "role2"}
}
```