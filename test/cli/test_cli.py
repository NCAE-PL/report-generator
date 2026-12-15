import subprocess
import sys


def test_cli_runs_and_creates_report(tmp_path):
    # Prepare template and dummy build_component
    template_dir = tmp_path / "template"
    template_dir.mkdir()
    html_file = template_dir / "index.html"
    html_file.write_text("<h1>{{ title }}</h1>")
    py_file = template_dir / "index.py"
    py_file.write_text("def build_component(input_dir):\n    return {'title': 'Hello from CLI'}\n")
    output_dir = tmp_path / "out"
    # Run CLI as subprocess
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "report_generator.cli",
            "--template",
            str(template_dir),
            "--input-dir",
            str(tmp_path),
            "--output-dir",
            str(output_dir),
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    out_file = output_dir / "index.html"
    assert out_file.exists()
    assert "Hello from CLI" in out_file.read_text()
