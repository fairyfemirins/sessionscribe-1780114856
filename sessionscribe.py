#!/usr/bin/env python3
import sys
import os
import time
import pyte
import click
import subprocess
from datetime import datetime
from typing import Optional, List


class TerminalRecorder:
    """Records terminal sessions using pyte for screen emulation."""

    def __init__(self, width: int = 80, height: int = 24):
        self.screen = pyte.Screen(width, height)
        self.stream = pyte.Stream()
        self.stream.attach(self.screen)
        self.commands: List[str] = []
        self.outputs: List[str] = []
        self.timestamps: List[str] = []
        self.current_command = ""
        self.recording = False

    def feed(self, data: str) -> None:
        """Feed terminal data to the emulator."""
        self.stream.feed(data)

    def start(self) -> None:
        """Start recording."""
        self.recording = True
        self.commands.append(self.current_command)
        self.timestamps.append(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def stop(self) -> None:
        """Stop recording and save output."""
        self.recording = False
        self.outputs.append("\n".join(self.screen.display))
        self.current_command = ""

    def get_session(self) -> dict:
        """Return recorded session as a dictionary."""
        return {
            "commands": self.commands,
            "outputs": self.outputs,
            "timestamps": self.timestamps,
        }


def generate_markdown(session: dict, exclude_sensitive: bool = False) -> str:
    """Generate Markdown from recorded session."""
    md = "# Terminal Session\n\n"
    for i, (cmd, output, timestamp) in enumerate(
        zip(session["commands"], session["outputs"], session["timestamps"])
    ):
        if exclude_sensitive and ("password" in cmd.lower() or "token" in cmd.lower()):
            cmd = "[REDACTED]"
        md += f"## Command {i + 1} ({timestamp})\n\n"
        md += f"**Input:**\n```bash\n{cmd}\n```\n\n"
        md += f"**Output:**\n```\n{output}\n```\n\n"
    return md


@click.command()
@click.option(
    "--exclude-sensitive",
    is_flag=True,
    help="Exclude sensitive commands (e.g., passwords, tokens) from output.",
)
@click.option(
    "--output",
    default="SESSION.md",
    help="Output Markdown file path.",
)
def main(exclude_sensitive: bool, output: str) -> None:
    """Record terminal session and export to Markdown."""
    recorder = TerminalRecorder()
    print("SessionScribe: Recording terminal session. Press Ctrl+D to stop.")

    if not sys.stdin.isatty():
        # Non-interactive mode for testing
        for data in sys.stdin:
            data = data.strip()
            if not recorder.recording:
                recorder.start()
            recorder.current_command += data + "\n"
            result = subprocess.run(
                data, shell=True, capture_output=True, text=True
            )
            recorder.feed(result.stdout + result.stderr)
            recorder.stop()
    else:
        # Interactive mode
        try:
            while True:
                try:
                    data = input()
                    if not recorder.recording:
                        recorder.start()
                    recorder.current_command += data + "\n"
                    result = subprocess.run(
                        data, shell=True, capture_output=True, text=True
                    )
                    recorder.feed(result.stdout + result.stderr)
                    recorder.stop()
                except EOFError:
                    break
        except KeyboardInterrupt:
            pass

    session = recorder.get_session()
    md = generate_markdown(session, exclude_sensitive)
    with open(output, "w") as f:
        f.write(md)
    print(f"Session saved to {output}")


if __name__ == "__main__":
    main()