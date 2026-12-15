import argparse
import logging
from pathlib import Path

from report_generator.engine import Engine
from report_generator.utils import date_today, generate_unique_name


def main() -> None:
    """
    Run the report generator CLI.

    Parse command line arguments and initiate the report generation process.
    """
    logging.basicConfig(level=logging.INFO, format="%(asctime)s (%(levelname)s): %(message)s")

    parser = argparse.ArgumentParser(description="ReportGen - HTML Report Generator")
    parser.add_argument(
        "--input-dir",
        default=".",
        help="Ścieżka do katalogu z plikami danych (domyślnie: .)",
    )
    parser.add_argument("--template", required=True, help="Ścieżka do szablonu Jinja2")
    parser.add_argument("--output-dir", default="report", help="Ścieżka wyjściowa")

    args = parser.parse_args()
    input_dir = Path(args.input_dir)
    template = Path(args.template)
    output_dir = Path(args.output_dir)

    engine = Engine(
        input_dir=input_dir,
        template=template,
        output=output_dir,
        extensions={
            "generate_unique_name": generate_unique_name,
            "date_today": date_today,
        },
    )

    engine.render_report()


if __name__ == "__main__":
    main()
