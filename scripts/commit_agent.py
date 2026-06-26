#!/usr/bin/env python3
"""Simple Git commit helper that uses your identity and supports optional push."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path
from typing import Optional


DEFAULT_NAME = "Priya Goyal"
DEFAULT_EMAIL = "priyagoyalofficial@gmail.com"


def run_command(command: list[str], cwd: Path) -> str:
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or f"Command failed: {' '.join(command)}")
    return result.stdout.strip()


def ensure_repo(path: Path) -> None:
    if not (path / ".git").exists():
        run_command(["git", "init"], path)


def get_git_config(path: Path, key: str) -> Optional[str]:
    result = subprocess.run(["git", "config", "--get", key], cwd=path, capture_output=True, text=True)
    if result.returncode != 0:
        return None
    return result.stdout.strip()


def configure_identity(path: Path, name: str, email: str) -> None:
    run_command(["git", "config", "user.name", name], path)
    run_command(["git", "config", "user.email", email], path)


def commit_changes(path: Path, message: str, dry_run: bool) -> None:
    if dry_run:
        print(f"Dry run: would commit with message: {message}")
        return

    run_command(["git", "add", "."], path)
    run_command(["git", "commit", "-m", message], path)
    print("Commit created successfully.")


def push_changes(path: Path, remote: str, branch: str, dry_run: bool) -> None:
    if dry_run:
        print(f"Dry run: would push to {remote}/{branch}")
        return

    run_command(["git", "push", "-u", remote, branch], path)
    print("Push completed successfully.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Commit the current project with your Git identity")
    parser.add_argument("-m", "--message", required=True, help="Commit message")
    parser.add_argument("--name", default=None, help="Git author name; defaults to the current Git config or Priya Goyal")
    parser.add_argument("--email", default=None, help="Git author email; defaults to the current Git config or priyagoyalofficial@gmail.com")
    parser.add_argument("--dry-run", action="store_true", help="Show what would happen without changing Git state")
    parser.add_argument("--push", action="store_true", help="Push the branch to GitHub after commit")
    parser.add_argument("--remote", default="origin", help="Remote name to push to")
    parser.add_argument("--branch", default=None, help="Branch name to push; defaults to the current branch")
    parser.add_argument("--path", default=".", help="Path to the repository")
    args = parser.parse_args()

    repo_path = Path(args.path).resolve()
    ensure_repo(repo_path)

    name = args.name or get_git_config(repo_path, "user.name") or DEFAULT_NAME
    email = args.email or get_git_config(repo_path, "user.email") or DEFAULT_EMAIL
    configure_identity(repo_path, name, email)

    print(f"Using git identity: {name} <{email}>")
    branch = args.branch or run_command(["git", "branch", "--show-current"], repo_path) or "main"

    if args.dry_run:
        print("Dry run enabled; no changes will be made.")

    commit_changes(repo_path, args.message, args.dry_run)

    if args.push:
        push_changes(repo_path, args.remote, branch, args.dry_run)

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)
