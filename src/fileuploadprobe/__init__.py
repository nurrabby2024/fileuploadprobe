"""FileUploadProbe: Tests file upload endpoints with size, type and parallel variants."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]