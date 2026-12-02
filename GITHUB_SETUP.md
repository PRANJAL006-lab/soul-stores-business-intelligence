# Publish to GitHub
1. Create a GitHub repository named `soul-stores-bi`.
2. Choose private visibility if the code is commercially sensitive.
3. From this project folder run:

```bash
git init
git add .
git status
git commit -m "Initial Soul Stores BI dashboard"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/soul-stores-bi.git
git push -u origin main
```

Replace YOUR-USERNAME with your GitHub username. Check staged files before pushing.
Never commit private workbooks, credentials, tokens or customer data.
