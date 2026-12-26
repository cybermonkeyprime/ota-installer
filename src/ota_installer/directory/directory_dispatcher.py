# src/ota_installer/directory/directory_dispatcher.py
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from ..dispatcher.dispatcher_template import DispatcherTemplate
from ..dispatcher.dispatcher_type import DispatcherType
from ..log_setup import LogType
from ..plugin.plugin_registry import Plugin
from ..variable.variable_director import VariableDirector
from .directory_type import DirectoryType


@Plugin.DISPATCHER.register(name=DispatcherType.DIRECTORY.value)
@dataclass
class DirectoryDispatcher(DispatcherTemplate):
    """Handles directory operations for the dispatcher."""

    director: VariableDirector

    def __post_init__(self) -> None:
        """Initializes the directory collection based on provided object."""
        self.collection = self.create_directory_dict(DirectoryType)
        LogType.INFO.write(
            "DirectoryDispatcher initialized with collection: "
            f"{self.collection}",
        )

    def create_directory_dict(self, enum: type[Enum]) -> dict[Enum, Path]:
        """Creates a directory collection from the boot image."""
        boot_image = self.director.directory.boot_image
        magisk_image = self.director.directories.magisk

        boot_dict: dict[Enum, Path] = {
            enum[name.upper()]: getattr(boot_image, name)
            for name in ["stock", "magisk"]
        }
        magisk_dict: dict[Enum, Path] = {
            enum[name.upper()]: Path(getattr(magisk_image, f"{name}_path"))
            for name in ["local", "remote"]
        }

        return {**boot_dict, **magisk_dict}


# Signed off by Brian Sanford on 20261226
