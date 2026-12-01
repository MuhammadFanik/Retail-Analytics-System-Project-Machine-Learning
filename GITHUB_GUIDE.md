# Publish to GitHub
Repository: retail-intelligence-sql. Description: SQL-first retail analytics, RFM clustering, market baskets and ranked product recommendations.
Create an empty public repository on GitHub. In the PyCharm terminal:
```bash
git init
git add README.md START_HERE.md LOCAL_SETUP_GUIDE.md PROJECT_GUIDE.md TECHNICAL_GUIDE.md EXPERIMENT_FINDINGS.md GITHUB_GUIDE.md DEPLOYMENT_GUIDE.md INTERVIEW_GUIDE.md VERIFICATION.md RESUME.md LINKEDIN.md CHECKLIST.md requirements.txt .gitignore .env.example compose.yaml sql src tests docs dashboard_template.html notebooks data/README.md
git commit -m "Build SQL-first retail intelligence system"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/retail-intelligence-sql.git
git push -u origin main
```
Before staging docs, check source license and exported contents. Never commit .env, raw CSVs or customer-level artifacts. Verify files online. For later changes use git add on selected files, git commit, git push. Add live URL to README after verifying it.
