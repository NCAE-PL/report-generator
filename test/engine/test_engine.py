from report_generator.engine import Engine


def test_engine_template_search(tmp_path):
    # Prepare fake template directory with HTML files
    template_dir = tmp_path / "template"
    template_dir.mkdir()
    (template_dir / "index.html").write_text("<h1>Test</h1>")
    (template_dir / "__partial.html").write_text("<div>Partial</div>")
    engine = Engine(input_dir=tmp_path, template=template_dir, output=tmp_path / "out")
    found = list(engine._template_search())
    # Only index.html should be found, not __partial.html
    assert any(f.name == "index.html" for f in found)
    assert not any(f.name == "__partial.html" for f in found)


def test_engine_render_report(tmp_path):
    # Prepare template and dummy build_component
    template_dir = tmp_path / "template"
    template_dir.mkdir()
    html_file = template_dir / "index.html"
    html_file.write_text("<h1>{{ title }}</h1>")
    py_file = template_dir / "index.py"
    py_file.write_text("def build_component(input_dir):\n    return {'title': 'Hello'}\n")
    output_dir = tmp_path / "out"
    engine = Engine(input_dir=tmp_path, template=template_dir, output=output_dir)
    engine.render_report()
    out_file = output_dir / "index.html"
    assert out_file.exists()
    assert "Hello" in out_file.read_text()
