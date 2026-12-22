import os
import subprocess
from pathlib import Path

import pytest

PRE_COMMIT = Path(__file__).resolve().parents[1] / ".githooks" / "pre-commit"


@pytest.mark.parametrize(("make_script", "exit_code"), [("exit 0", 0), ("echo fixed >> a.txt", 1)])
def test_pre_commit_never_stages_and_fails_when_fixes_change_files(
    tmp_path: Path, make_script: str, exit_code: int
) -> None:
    repo = tmp_path / "repo"
    fake_bin = tmp_path / "bin"
    repo.mkdir()
    fake_bin.mkdir()
    fake_make = fake_bin / "make"
    fake_make.write_text(f"#!/bin/sh\n{make_script}\n")
    fake_make.chmod(0o755)
    # Git sets GIT_DIR and friends when it runs this suite from a hook; without removing them
    # these commands would act on the real repo.
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env["PATH"] = f"{fake_bin}{os.pathsep}{env['PATH']}"

    def git(*args: str) -> str:
        command = ["git", *args]
        return subprocess.run(
            command, cwd=repo, env=env, check=True, capture_output=True, text=True
        ).stdout

    git("init", "--quiet")
    (repo / "a.txt").write_text("staged\n")
    git("add", "a.txt")
    (repo / "a.txt").write_text("staged\nunstaged\n")

    result = subprocess.run(
        [str(PRE_COMMIT)], cwd=repo, env=env, check=False, capture_output=True, text=True
    )

    assert result.returncode == exit_code, result.stderr
    assert git("show", ":a.txt") == "staged\n"
