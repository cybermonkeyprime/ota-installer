from .versioning.version_config import SoftwareInfo

version: type[SoftwareInfo] = SoftwareInfo
__version__: str = version.version()
