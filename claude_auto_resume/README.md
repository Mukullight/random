# Restart Claude Code sessions after a usage limit

A systemd user timer runs `auto_resume.py` every 5 minutes. The script finds local Claude Code sessions that were stopped by a usage limit, waits until the limit has reset, and restarts them in the background, one per run. Waiting uses no Claude usage.

## Install (Linux with systemd)

    mkdir -p ~/.claude/auto-resume ~/.config/systemd/user
    cp auto_resume.py ~/.claude/auto-resume/
    cp claude-auto-resume.service claude-auto-resume.timer ~/.config/systemd/user/
    systemctl --user daemon-reload
    systemctl --user enable --now claude-auto-resume.timer

## Use

- See what it would restart: `python3 ~/.claude/auto-resume/auto_resume.py --dry-run`
- History: `~/.claude/auto-resume/log.txt`
- Turn off: `touch ~/.claude/auto-resume/off` (delete that file to turn it back on)

## Limits

- The computer must be on, awake and logged in.
- If the stopped session is still open in an editor, the work continues in a copy. Find it with `claude agents`.
- A restarted session that needs a permission waits for you to answer.
- A session is restarted at most 3 times in a row without a new message from you.
- Claude Code must already trust the session's folder.
