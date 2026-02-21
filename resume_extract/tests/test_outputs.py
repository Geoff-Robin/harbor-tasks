import json
import sys

def verify():
    try:
        # Note: Your instruction says /app/summary.json
        with open('/app/summary.json', 'r') as f:
            data = json.load(f)
        
        # 1. Check Experience
        if data.get("years_of_experience") != 4:
            return False
            
        # 2. Check Skills (case-insensitive subset check)
        expected_skills = {"python", "react", "docker", "go", "node.js"}
        actual_skills = {s.lower() for s in data.get("skills", [])}
        if not expected_skills.issubset(actual_skills):
            return False

        # 3. Check Companies
        expected_companies = {"google", "meta"}
        actual_companies = {c.lower() for c in data.get("companies", [])}
        if expected_companies != actual_companies:
            return False
            
        # 4. Check Roles
        roles = data.get("role", {})
        if roles.get("Google") != "Cloud Infrastructure Engineer" or \
           roles.get("Meta") != "Full Stack Developer":
            return False

        return True
    except Exception as e:
        return False

if verify():
    print("1.0")
else:
    print("0.0")