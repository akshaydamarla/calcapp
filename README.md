# Python Calculator Application

A simple command-line calculator created as a Git/GitHub-friendly Adaptive Software Engineering lab project.

## Features

- Addition
- Subtraction
- Multiplication
- Division
- Modulus
- Power
- Input validation
- Division-by-zero handling
- Automated unit tests
- GitHub Actions CI

## Requirements

- Python 3.9 or later
- Git
- GitHub account

No external Python packages are required.

## Run the application

```bash
python3 calculator.py
```

Example:

```text
Enter expression (e.g. 12 * 5): 25 * 4
Result: 100
```

## Run tests

```bash
python3 -m unittest discover -s tests -v
```

## Git workflow

```bash
git init
git add .
git commit -m "Initial calculator application"
git branch -M main
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main
```

Create feature branches:

```bash
git checkout -b feature-power
git add .
git commit -m "Add power operation"
git push -u origin feature-power

git checkout main
git merge feature-power
git push origin main
```

The repository also contains a GitHub Actions workflow that runs the unit tests whenever code is pushed or a pull request is opened.
