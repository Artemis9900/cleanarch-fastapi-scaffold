from pathlib import Path

from click.testing import CliRunner

from fastclean.cli import main
from fastclean.core import build_skeleton, slugify_package_name


def test_slugify_package_name():
    assert slugify_package_name("My FastAPI App") == "my_fastapi_app"
    assert slugify_package_name("FastAPI-2025!") == "fastapi_2025"
    assert slugify_package_name("   ") == "app"


def test_build_skeleton_writes_expected_files(tmp_path: Path):
    files = build_skeleton(tmp_path / "demo", "Demo Project")
    expected = [
        "README.md",
        "requirements.txt",
        ".gitignore",
        "app/main.py",
        "app/core/config.py",
        "app/api/v1/endpoints/health.py",
    ]
    for rel in expected:
        assert rel in files
        assert files[rel].exists()


def test_generated_main_py_compiles(tmp_path: Path):
    files = build_skeleton(tmp_path / "demo", "Demo Project")
    main_py = files["app/main.py"].read_text(encoding="utf-8")
    compile(main_py, "app/main.py", "exec")


def test_create_command(tmp_path: Path):
    runner = CliRunner()
    out = tmp_path / "api-service"
    result = runner.invoke(main, ["create", str(out), "--name", "My API Service"])
    assert result.exit_code == 0, result.output
    assert (out / "app" / "main.py").exists()
    assert "Generated" in result.output


def test_help_command():
    runner = CliRunner()
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "fastclean" in result.output
