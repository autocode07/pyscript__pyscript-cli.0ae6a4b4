import datetime
import json
from pathlib import Path
from typing import Optional

import jinja2
import toml

from pyscript import config

_env = jinja2.Environment(loader=jinja2.PackageLoader("pyscript"))


def string_to_html(input_str: str, title: str, output_path: Path) -> None:
    """Write a Python script string to an HTML file template."""
    template = _env.get_template("basic.html")
    with output_path.open("w") as fp:
        fp.write(template.render(code=input_str, title=title))


def file_to_html(input_path: Path, title: str, output_path: Optional[Path]
    ) ->None:
    """Write a Python script string to an HTML file template."""
    # Read the Python script content from the input file
    with input_path.open("r", encoding="utf-8") as fp:
        input_str = fp.read()
    
    # If no output path is provided, create one by changing the extension to .html
    if output_path is None:
        output_path = input_path.with_suffix(".html")
    
    # Use the existing string_to_html function to write the HTML
    string_to_html(input_str, title, output_path)


def create_project(
    app_name: str,
    app_description: str,
    author_name: str,
    author_email: str,
) -> None:
    """
    New files created:

    pyscript.json - project metadata
    index.html - a "Hello world" start page for the project.

    TODO: more files to add to the core project start state.
    """
    context = {
        "name": app_name,
        "description": app_description,
        "type": "app",
        "author_name": author_name,
        "author_email": author_email,
        "version": f"{datetime.date.today().year}.1.1",
    }
    app_dir = Path(".") / app_name
    app_dir.mkdir()
    manifest_file = app_dir / config["project_config_filename"]
    with manifest_file.open("w", encoding="utf-8") as fp:
        if str(manifest_file).endswith(".json"):
            json.dump(context, fp)
        else:
            toml.dump(context, fp)

    index_file = app_dir / "index.html"
    string_to_html('print("Hello, world!")', app_name, index_file)
