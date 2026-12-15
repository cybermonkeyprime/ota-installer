import sys
from importlib import import_module


def import_filter(importer: str, name: str, fromlist: tuple[str, ...]) -> bool:
    """
    Python 3.15 Runtime Import Filter (PEP 810).
    Returns True to defer/lazy-load; False to force immediate eager execution.
    """
    if name and (name.endswith("plugin.loader") or "plugin" in name):
        return False  # Force immediate eager load to execute registration code

    eager_packages = {
        "ota_installer",
        "typer",
        "loguru",
        "dependency_injector",
    }

    root_package = name.lstrip(".").split(".")[0]

    if name.startswith(".") and importer.startswith("ota_installer"):
        return False

    return root_package not in eager_packages


# Configure the runtime before executing application code
if hasattr(sys, "set_lazy_imports_filter"):
    sys.set_lazy_imports_filter(import_filter)  # ty: ignore[invalid-argument-type]
    sys.set_lazy_imports("all")  # pyrefly: ignore[missing-attribute]

from .command_line_interface import cli


def load_plugins() -> None:
    """Import plugin modules to populate their registries."""
    import_module("ota_installer.plugin.loader.dispatcher_plugin_loader")
    import_module("ota_installer.plugin.loader.task_plugin_loader")


def main() -> None:
    """Entry point for the application.

    Initializes the command line interface.
    """
    load_plugins()
    cli()


if __name__ == "__main__":
    main()
