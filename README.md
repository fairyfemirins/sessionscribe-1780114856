# SessionScribe

Terminal session auto-documenter. Records terminal sessions and generates a `SESSION.md` file with commands, outputs, and timestamps.

## Features
- Records terminal sessions and exports to Markdown.
- Supports `--exclude-sensitive` to redact passwords/tokens.
- Non-interactive mode for scripting and testing.
- Lightweight, no external API dependencies.

## Installation
```bash
python3 -m venv venv
source venv/bin/activate
pip install pyte click
```

## Usage
```bash
# Record a session (interactive)
python sessionscribe.py --output SESSION.md

# Record a session (non-interactive, for testing)
echo "ls -l" | python sessionscribe.py --output SESSION.md

# Exclude sensitive commands
python sessionscribe.py --exclude-sensitive --output SESSION.md
```

## Technical Architecture
- **Terminal Emulation**: Uses `pyte` to emulate a terminal screen.
- **CLI**: Built with `click` for argument parsing.
- **Output**: Generates structured Markdown with commands, outputs, and timestamps.
- **Sensitive Data**: Redacts commands containing `password` or `token` if `--exclude-sensitive` is set.

## Example Output
See [`SESSION_TEST.md`](SESSION_TEST.md) for an example.

## Note
This repository was published under `fairyfemirins/sessionscribe-1780114856` due to namespace restrictions in cron mode.
To transfer to `femirins/sessionscribe`:
1. Go to: [https://github.com/fairyfemirins/sessionscribe-1780114856/settings](https://github.com/fairyfemirins/sessionscribe-1780114856/settings)
2. Under "Danger Zone", select "Transfer repository".
3. Enter `femirins/sessionscribe` as the new owner.