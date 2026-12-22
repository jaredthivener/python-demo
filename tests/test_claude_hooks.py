import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOKS_DIR = ROOT / ".claude" / "hooks"


def run_hook(name: str, payload: dict[str, object]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [str(HOOKS_DIR / name)],
        input=json.dumps(payload),
        env={**os.environ, "CLAUDE_PROJECT_DIR": str(ROOT)},
        capture_output=True,
        text=True,
        check=False,
    )


def test_settings_reference_executable_hooks() -> None:
    settings = json.loads((ROOT / ".claude" / "settings.json").read_text())
    commands = [
        hook["command"]
        for groups in settings["hooks"].values()
        for group in groups
        for hook in group["hooks"]
    ]

    assert len(commands) == 2
    for command in commands:
        script = Path(command.replace('"$CLAUDE_PROJECT_DIR"', str(ROOT)))
        assert os.access(script, os.X_OK), script


# Only the early exit is tested: the normal path runs pytest, which would recurse.
def test_stop_hook_does_not_loop_when_already_active() -> None:
    result = run_hook("verify-fastapi.sh", {"stop_hook_active": True})

    assert (result.returncode, result.stderr) == (0, "")


def test_format_hook_leaves_files_outside_the_repo_alone(tmp_path: Path) -> None:
    outside = tmp_path / "outside.py"
    outside.write_text("x=1\n")

    result = run_hook("format-python.sh", {"tool_input": {"file_path": str(outside)}})

    assert result.returncode == 0
    assert outside.read_text() == "x=1\n"
