"""Generation matrix tests for the Research Engineering Template.

Each test runs Copier (subprocess, temp dirs) for one answer combination
and asserts the generated tree: expected files present, foreign-language
files absent, no unresolved Jinja, valid OpenCode/OpenSpec config, and
resolvable Markdown links.
"""

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

try:
    import tomllib
except ModuleNotFoundError:  # Python < 3.11
    import tomli as tomllib

REPO = Path(__file__).resolve().parents[1]

pytestmark = pytest.mark.skipif(
    shutil.which("copier") is None, reason="copier not on PATH (uv tool install copier)"
)

LINK_RE = re.compile(r"\]\(([^)\s]+)\)")


def generate(tmp_path: Path, name: str, **answers) -> Path:
    """Run `copier copy` with a data file; return destination path."""
    dest = tmp_path / name
    data = {
        "project_description": "Matrix test project.",
        "author_name": "Matrix Tester",
        "organization": "",
        "copyright_year": "2026",
        "license": "MIT",
        "enable_opencode": True,
        "enable_openspec": True,
        "enable_github_actions": False,
        "enable_docker": False,
        "enable_dvc": False,
        "enable_jupyter": False,
        "enable_mlflow": False,
        "enable_mkdocs": False,
        "init_git": False,
    }
    data.update(answers)
    data_file = tmp_path / f"{name}-answers.yml"
    data_file.write_text(yaml.safe_dump(data), encoding="utf-8")
    proc = subprocess.run(
        [
            "copier",
            "copy",
            "--trust",
            "--defaults",
            "--data-file",
            str(data_file),
            str(REPO),
            str(dest),
        ],
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert proc.returncode == 0, (
        f"copier failed for {name}:\n{proc.stdout[-2000:]}\n{proc.stderr[-4000:]}"
    )
    return dest


def tree(dest: Path) -> set[str]:
    return {
        str(p.relative_to(dest))
        for p in dest.rglob("*")
        if p.is_file() and ".git" not in p.parts
    }


def assert_common(dest: Path) -> None:
    files = tree(dest)
    # Answers file recorded (official Copier pattern).
    assert ".copier-answers.yml" in files
    answers = yaml.safe_load((dest / ".copier-answers.yml").read_text(encoding="utf-8"))
    assert answers["project_name"]
    # No unresolved template artifacts anywhere.
    for rel in files:
        assert not rel.endswith(".jinja"), f"unrendered suffix: {rel}"
        assert "{%" not in rel and "{{" not in rel, f"unrendered name: {rel}"
        text = (dest / rel).read_bytes()
        try:
            decoded = text.decode("utf-8")
        except UnicodeDecodeError:
            continue
        assert "{{" not in decoded, f"unresolved {{{{ in {rel}"
        assert "{%" not in decoded, f"unresolved {{% in {rel}"
    # Core files always present.
    for core in ("README.md", "AGENTS.md", "CONTRIBUTING.md", "LICENSE"):
        assert core in files, f"missing core file {core}"
    # Markdown relative links resolve.
    for md in dest.rglob("*.md"):
        if ".git" in md.parts:
            continue
        for target in LINK_RE.findall(md.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            link_path = target.split("#", 1)[0]
            if not link_path:
                continue
            assert (md.parent / link_path).exists(), (
                f"broken link in {md.relative_to(dest)}: {target}"
            )


def assert_opencode_valid(dest: Path) -> set[str]:
    cfg = json.loads((dest / "opencode.jsonc").read_text(encoding="utf-8"))
    assert cfg["$schema"] == "https://opencode.ai/config.json"
    agents_dir = dest / ".opencode" / "agents"
    agent_ids = {p.stem for p in agents_dir.glob("*.md")}
    assert {"researcher", "engineer", "reviewer"} <= agent_ids
    assert cfg["default_agent"] in agent_ids
    skills_dir = dest / ".opencode" / "skills"
    skill_ids = {p.parent.name for p in skills_dir.glob("*/SKILL.md")}
    assert len(skill_ids) >= 7
    for skill in skills_dir.glob("*/SKILL.md"):
        head = skill.read_text(encoding="utf-8")[:2000]
        assert "description:" in head, f"skill without description: {skill}"
    return agent_ids


def assert_openspec_valid(dest: Path) -> None:
    cfg = yaml.safe_load((dest / "openspec" / "config.yaml").read_text(encoding="utf-8"))
    assert cfg["schema"] == "spec-driven"
    assert cfg["context"].strip()
    assert {"specs", "design", "tasks"} <= set(cfg["rules"].keys())
    assert (dest / "openspec" / "specs").is_dir()
    assert (dest / "openspec" / "changes" / "archive").is_dir()


def assert_no_language_files(files: set[str], keep: str) -> None:
    foreign = {
        "python": {"pyproject.toml", ".python-version"},
        "rust": {"Cargo.toml", "rust-toolchain.toml"},
        "matlab": set(),
        "r": {"DESCRIPTION", "NAMESPACE", ".lintr"},
    }
    for lang, names in foreign.items():
        if lang == keep:
            continue
        for n in names:
            assert n not in files, f"{lang} file {n} leaked into {keep} project"
    if keep != "matlab":
        assert not [f for f in files if f.endswith(".m")], "MATLAB files leaked"
    if keep != "python":
        assert not [f for f in files if f.endswith(".py")], "Python files leaked"
    if keep != "rust":
        assert not [f for f in files if f.endswith(".rs")], "Rust files leaked"
    if keep != "r":
        assert not [f for f in files if f.endswith(".R")], "R files leaked"


# ---------------------------------------------------------------------------
# The seven required matrix cases (+ extras)
# ---------------------------------------------------------------------------


def test_01_generic_research(tmp_path):
    dest = generate(
        tmp_path, "generic-research",
        project_name="Generic Research", profile="research", language="generic",
    )
    assert_common(dest)
    files = tree(dest)
    for expected in (
        "research/references.md", "research/notes/README.md",
        "experiments/definitions/README.md", "experiments/templates/experiment.md",
        "benchmarks/scenarios/README.md", "src/README.md",
        "docs/experiments.md", "tests/README.md",
    ):
        assert expected in files, f"missing {expected}"
    assert_no_language_files(files, "generic")
    assert "docs/architecture/README.md" not in files
    assert_opencode_valid(dest)
    assert_openspec_valid(dest)


def test_02_python_research(tmp_path):
    dest = generate(
        tmp_path, "python-research",
        project_name="Video Research Platform", profile="research", language="python",
    )
    assert_common(dest)
    files = tree(dest)
    for expected in (
        "pyproject.toml", ".python-version",
        "src/video_research_platform/__init__.py",
        "src/video_research_platform/core.py",
        "tests/test_smoke.py", "research/references.md",
    ):
        assert expected in files, f"missing {expected}"
    assert_no_language_files(files, "python")
    assert ".dvc/config" not in files  # DVC off by default (contrast case 06)
    project = tomllib.loads((dest / "pyproject.toml").read_text(encoding="utf-8"))
    assert project["project"]["name"] == "video-research-platform"
    assert_opencode_valid(dest)
    assert_openspec_valid(dest)


def test_03_rust_software(tmp_path):
    dest = generate(
        tmp_path, "rust-software",
        project_name="Rust Service", profile="software", language="rust",
    )
    assert_common(dest)
    files = tree(dest)
    for expected in (
        "Cargo.toml", "rust-toolchain.toml", "src/main.rs", "src/lib.rs",
        "tests/smoke.rs", "docs/architecture/README.md", "docs/api/README.md",
        "docs/development/README.md", "docs/deployment/README.md",
    ):
        assert expected in files, f"missing {expected}"
    assert_no_language_files(files, "rust")
    assert not any(f.startswith("research/") for f in files)
    assert not any(f.startswith("experiments/") for f in files)
    crate = tomllib.loads((dest / "Cargo.toml").read_text(encoding="utf-8"))
    assert crate["package"]["name"] == "rust-service"
    assert_openspec_valid(dest)


def test_04_matlab_research(tmp_path):
    dest = generate(
        tmp_path, "matlab-research",
        project_name="Signal Lab", profile="research", language="matlab",
    )
    assert_common(dest)
    files = tree(dest)
    for expected in (
        "run_all_tests.m", "src/signal_lab/signal_labMain.m",
        "tests/Testsignal_labMain.m", "research/references.md",
    ):
        assert expected in files, f"missing {expected}"
    assert_no_language_files(files, "matlab")
    main_m = (dest / "src/signal_lab/signal_labMain.m").read_text(encoding="utf-8")
    assert "function out = signal_labMain()" in main_m


def test_05_r_aiml(tmp_path):
    dest = generate(
        tmp_path, "r-aiml",
        project_name="Vision ML", profile="ai-ml", language="r",
    )
    assert_common(dest)
    files = tree(dest)
    for expected in (
        "DESCRIPTION", "NAMESPACE", ".lintr", "R/vision.ml.R",
        "tests/testthat.R", "tests/testthat/test-smoke.R",
        "datasets/README.md", "models/README.md", "evaluation/README.md",
        "research/references.md", "experiments/definitions/README.md",
    ):
        assert expected in files, f"missing {expected}"
    assert_no_language_files(files, "r")
    assert "docs/architecture/README.md" not in files
    description = (dest / "DESCRIPTION").read_text(encoding="utf-8")
    assert "Package: vision.ml" in description


def test_06_python_research_dvc(tmp_path):
    dest = generate(
        tmp_path, "python-research-dvc",
        project_name="Data Study", profile="research", language="python",
        enable_dvc=True,
    )
    assert_common(dest)
    files = tree(dest)
    assert ".dvc/config" in files and ".dvcignore" in files
    assert ".dvc/.gitignore" in files
    assert_no_language_files(files, "python")


def test_07_generic_software_opencode_disabled(tmp_path):
    dest = generate(
        tmp_path, "generic-software-noopencode",
        project_name="Plain Software", profile="software", language="generic",
        enable_opencode=False,
    )
    assert_common(dest)
    files = tree(dest)
    assert not any(f.startswith(".opencode/") for f in files)
    assert "opencode.jsonc" not in files
    assert "AGENTS.md" in files
    assert "docs/architecture/README.md" in files
    assert_openspec_valid(dest)  # OpenSpec still on


def test_08_all_extensions_python(tmp_path):
    dest = generate(
        tmp_path, "python-all-extensions",
        project_name="Full Stack Trial", profile="software", language="python",
        enable_docker=True, enable_dvc=True, enable_jupyter=True,
        enable_mlflow=True, enable_mkdocs=True, enable_github_actions=True,
    )
    assert_common(dest)
    files = tree(dest)
    for expected in (
        "Dockerfile", ".dockerignore", ".dvc/config", "notebooks/example.ipynb",
        "mlflow/README.md", "mkdocs.yml", "docs/index.md",
        ".github/workflows/ci.yml",
    ):
        assert expected in files, f"missing {expected}"
    ci = (dest / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "uv run pytest" in ci and "cargo" not in ci
    notebook = json.loads((dest / "notebooks" / "example.ipynb").read_text(encoding="utf-8"))
    assert notebook["nbformat"] == 4


def test_09_openspec_disabled(tmp_path):
    dest = generate(
        tmp_path, "generic-software-noopenspec",
        project_name="No Specs Software", profile="software", language="generic",
        enable_openspec=False,
    )
    assert_common(dest)
    assert not (dest / "openspec").exists()
    assert_opencode_valid(dest)


def test_10_git_init_task(tmp_path):
    if shutil.which("git") is None:
        pytest.skip("git not available")
    dest = generate(
        tmp_path, "python-gitinit",
        project_name="Git Init Trial", profile="software", language="python",
        init_git=True,
    )
    assert (dest / ".git").is_dir()
    assert_common(dest)
