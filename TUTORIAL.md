# SessionScribe: Reproducible Tutorial

This tutorial guides you through installing, testing, and using SessionScribe.

## Prerequisites
- Python 3.8+
- `pip`

## Step 1: Clone the Repository
```bash
git clone https://github.com/femirins/sessionscribe.git
cd sessionscribe
```

## Step 2: Install Dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install pyte click
```

## Step 3: Test the Script
```bash
echo "ls -l" | python sessionscribe.py --output SESSION_TEST.md
cat SESSION_TEST.md
```

## Step 4: Record a Session
```bash
# Interactive mode
python sessionscribe.py --output SESSION.md
# Type commands, then press Ctrl+D to stop
```

## Step 5: Exclude Sensitive Commands
```bash
echo "echo 'my password is 123'" | python sessionscribe.py --exclude-sensitive --output SESSION_REDACTED.md
cat SESSION_REDACTED.md
```

## Expected Output
```markdown
# Terminal Session

## Command 1 (2026-05-30 04:18:47)

**Input:**
```bash
[REDACTED]
```

**Output:**
```
my password is 123
```
```