import importlib
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import Any, Callable

from jinja2 import Environment, FileSystemLoader


class Engine:
    """
    Engine Class.

    A class that represents the report generator engine, responsible for rendering reports
    using Jinja2 templates and Python scripts for dynamic content generation.
    """

    def __init__(
        self,
        input_dir: Path,
        template: Path,
        output: Path,
        extensions: dict[str, Any] | None = None,
    ) -> None:
        """
        Initialize the report generator engine with input directory, template, and output path.

        Args:
            input_dir (Path): Path to the directory containing input data files.
            template (Path): Path to the Jinja2 template file.
            output (Path): Path where the generated report will be saved.
            extensions (dict[str, Any], optional): Additional Jinja2 extensions or globals. Defaults to None.

        """
        self.input_dir = input_dir
        self.template = template
        self.output = output
        self.extensions = extensions or {}

        # Ensure the output directory exists
        self.output.mkdir(parents=True, exist_ok=True)

    def _template_search(self) -> Iterator[Path]:
        """
        Search for HTML template files in the template directory.

        Yield all HTML template files in the template directory, excluding files
        whose names start with '__'.

        Returns:
            Iterator[Path]: Paths to HTML template files to be rendered.

        """
        for file in self.template.glob("**/*"):
            # Exclude hidden and python files and include only the specified template
            if not file.name.startswith("__") and not file.name.endswith(".py") and file != self.template:
                relative_path = file.relative_to(self.template)
                # check if eny parent is hidden
                if any(part.startswith("__") for part in relative_path.parts):
                    continue

                # Copy directory structure
                if file.is_dir():
                    (self.output / relative_path).mkdir(parents=True, exist_ok=True)

                # Copy non html files
                elif file.suffix != ".html":
                    if not (self.output / relative_path).exists():
                        with open(file, "rb") as src, open(self.output / relative_path, "wb") as dst:
                            dst.write(src.read())

                else:
                    relative_path = file.relative_to(self.template)
                    yield relative_path

    def load_build_function(self, script_path: Path) -> Callable:
        """
        Dynamically loads the build_component function from a Python script.

        Args:
            script_path (Path): Path to the Python script containing build_component.

        Returns:
            Callable: The build_component function from the script.

        """
        if not script_path.exists():
            raise FileNotFoundError(f"Script not found: {script_path}")

        if not script_path.suffix == ".py":
            raise ImportError(f"Expected a .py file, got: {script_path}")

            # 🔍 Znajdź najwyższy katalog zawierający __init__.py (czyli korzeń pakietu)
        package_root = script_path.parent
        package_parts = []

        while (package_root / "__init__.py").exists():
            package_parts.insert(0, package_root.name)
            package_root = package_root.parent

        # 🔹 Nazwa modułu i pełna nazwa pakietu (jeśli dotyczy)
        module_name = script_path.stem
        full_module_name = ".".join(package_parts + [module_name]) if package_parts else module_name

        # 🔹 Upewnij się, że katalog korzenia pakietu jest w sys.path
        sys.path.insert(0, str(package_root))
        try:
            spec = importlib.util.spec_from_file_location(full_module_name, script_path)
            if spec is None or spec.loader is None:
                raise ImportError(f"Could not create import spec for {script_path}")

            module = importlib.util.module_from_spec(spec)

            # 🔧 Jeśli to plik w pakiecie, ustaw poprawny kontekst pakietu
            if package_parts:
                module.__package__ = ".".join(package_parts)

            spec.loader.exec_module(module)
        finally:
            sys.path.pop(0)

        # 🔍 Znajdź i zwróć build_component
        if not hasattr(module, "build_component"):
            raise ImportError(f"{script_path} does not define build_component().")

        func = module.build_component
        if not callable(func):
            raise TypeError(f"'build_component' in {script_path} is not callable")

        return func

    def render_report(self) -> None:
        """
        Render the report using the provided template directory.

        For each HTML file (excluding those
        starting with '__'), if a corresponding Python file exists, it loads the build_component
        function and uses its output as the context for rendering the template. The rendered HTML
        files are saved to the output directory.
        """
        for template_file in self._template_search():
            file = self.template / template_file
            env = Environment(loader=FileSystemLoader(str(self.template)))

            # Add any extensions to the Jinja2 environment
            for key, value in self.extensions.items():
                env.globals[key] = value

            template = env.get_template(template_file.as_posix())

            if (file.parent / f"{file.stem}.py").exists():
                # Import the module dynamically
                module_name = Path(f"{file.parent}/{file.stem}.py")
                build_func = self.load_build_function(module_name)

                context: dict[str, Any] = build_func(self.input_dir)
            else:
                # If no Python module is found, use an empty context
                context = {}

            # Render the template with the context
            rendered_content = template.render(context)

            with open(self.output / template_file, "x", encoding="utf-8") as f:
                f.write(rendered_content)
