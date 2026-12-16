# src/ota_installer/variables/variable_director.py
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Self

from ota_installer.directory.directory_dispatcher import DirectoryDispatcher

from ..directory.directory_pipeline import (
    DirectoryPipeline,
    set_directory_pipeline,
)
from ..dispatcher.dispatcher_builder import build_dispatcher
from ..image.magisk.magisk_image_info import MagiskImagePath
from ..log_setup import LogType
from .variable_invocations import (
    MagiskPathInvocation,
)
from .variable_renderers import VariableType


@dataclass
class VariableDirector:
    """Manages variables for OTA installation."""

    path: Path = field(default_factory=Path)

    def __post_init__(self) -> None:
        self.magisk_image: str = "place_holder"

    def set_base_variables(self) -> Self:
        self.base_variables = VariableType.CONTEXT.build(file_path=self.path)
        if self.undefined_variables_error():
            LogType.ERROR.raise_error(
                exception_type=AttributeError,
                response="Variables are unset or invalid",
            )
        return self

    def undefined_variables_error(self) -> bool:
        is_none: bool = self.base_variables is None
        is_zero_length_str: bool = (
            isinstance(self.base_variables, str)
            and len(self.base_variables) == 0
        )
        return is_none or is_zero_length_str

    def set_filenames(self):
        self.file_name = VariableType.FILE_NAME.build(
            path=self.file_path, parts=self.file_parts
        )
        self.file_paths = VariableType.FILE_PATH.build(parts=self.file_parts)
        return self

    def set_directories(self) -> Self:
        from ..image.boot.boot_image_container import BootImageContainer

        self.ota_parent_directory: Path = self.path.parent
        self.directory: DirectoryPipeline = set_directory_pipeline(
            parent_directory=self.file_name.path.parent
        )

        self.boot_directories: BootImageContainer = BootImageContainer.create()
        self.directories: DirectoryDispatcher = VariableType.DIRECTORY.build(
            magisk=MagiskPathInvocation(
                local_path=MagiskImagePath.LOCAL_PATH.value,
                remote_path=MagiskImagePath.REMOTE_PATH.value,
            ),
        )
        self.image_name: dict[str, str] = {
            "patched": self.file_paths.magisk_image_name,
        }
        return self

    @property
    def file_path(self) -> Path:
        return self.base_variables.file_path

    @property
    def file_parts(self) -> Path:
        return self.base_variables.file_parts

    def to_context(self) -> tuple:
        from pprint import pprint

        variable_api: tuple[str, ...] = tuple(
            {
                "files_paths": asdict(self.file_paths),
                "directory_paths": {
                    "parent": self.ota_parent_directory,
                    "boot_paths": asdict(self.boot_directories),
                }
                | asdict(self.directories),
            }
        )
        pprint(variable_api)
        return variable_api

    def get_dispatcher(self, process_type) -> object:
        """Retrieves the dispatcher for the given process type."""
        return build_dispatcher(process_type, self)


def variable_pipeline(path: Path) -> VariableDirector:
    """Create a VariableDirector instance after validating the file path."""
    if not is_zip_valid_path(path):
        LogType.CRITICAL.raise_error(FileNotFoundError, f"{path} is not valid")

    return (
        VariableDirector(path=path)
        .set_base_variables()
        .set_filenames()
        .set_directories()
    )


def is_zip_valid_path(path: Path) -> Path:
    from ..validation.ota_package_validator import validate_ota_package

    return validate_ota_package(path)


# Signed off by Brian Sanford on 20261215
