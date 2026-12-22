from dataclasses import dataclass, field
from pathlib import Path

from ..dispatcher.dispatcher_template import DispatcherTemplate
from ..dispatcher.dispatcher_type import DispatcherType
from ..plugin.plugin_registry import Plugin


@Plugin.DISPATCHER.register(name=DispatcherType.VARIABLE.value)
@dataclass
class VariableTypeDispatcher(DispatcherTemplate):
    """Dispatcher for handling variable types."""

    obj: type = field(default_factory=lambda: type)
    collection: frozendict[str, str | Path] = field(init=False)  # pyrefly: ignore(unkown-name)

    def __post_init__(self) -> None:
        """Initializes the collection of paths based on the provided object."""
        self.collection = self._initialize_collection()

    def _initialize_collection(self) -> frozendict[str, str | Path]:  # pyrefly: ignore(unkown-name)
        """Creates a collection of paths and log file."""
        return frozendict(  # pyrefly: ignore(unkown-name)
            {
                "path.name": Path(self.obj.path).name,
                "path.parent": Path(self.obj.path).parent,
                "log_file": self.obj.file_paths.log_file,
            }
        )
