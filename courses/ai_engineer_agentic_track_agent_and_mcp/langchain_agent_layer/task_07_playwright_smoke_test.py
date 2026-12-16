import subprocess
from pathlib import Path


def run_command(command: list[str]) -> None:
    print(f"Running: {' '.join(command)}")
    result = subprocess.run(command, text=True)

    if result.returncode != 0:
        raise RuntimeError(
            f"Command failed with exit code {result.returncode}: "
            f"{' '.join(command)}"
        )


run_command(["node", "--version"])
run_command(["npx", "--version"])

run_command([
    "npx",
    "-y",
    "playwright@latest",
    "screenshot",
    "--channel=chrome",
    "https://news.ycombinator.com",
    "playwright_check.png",
])

screenshot = Path("playwright_check.png")

if screenshot.exists():
    print(f"Screenshot saved: {screenshot.resolve()}")
else:
    raise FileNotFoundError("Screenshot was not created.")