from typing import Any
import json
from pathlib import Path
from src.clases.GameConfig import GameConfig


class ParserError(Exception):
    """Raised when CLI arguments, file access, or JSON syntax fail."""


class Parser:
    def __init__(self, filepath: str | Path) -> None:
        """Initialize the parser and validate the configuration file path.

        Args:
            filepath: Path to the configuration file.

        Raises:
            ParserError: If the file does not exist, is not a regular file,
                or does not have a .json extension.
        """
        self._filepath = Path(filepath)
        self._validate_path()

    @property
    def filepath(self) -> Path:
        """Return the validated configuration file path.

        Returns:
            Path object pointing to the configuration file.
        """
        return self._filepath

    @staticmethod
    def validate_cli_args(args: list[str]) -> Path:
        """Validate command-line arguments and return the config path.

        Args:
            args: List of arguments from sys.argv.

        Returns:
            Path object for the configuration file.

        Raises:
            ParserError: If the argument count is not exactly one file.
        """
        if len(args) != 2:
            raise ParserError("Usage: python3 pac-man.py <config.json>")
        return Path(args[1])

    def parse(self) -> GameConfig:
        """Read the file line by line, skip comments, and build GameConfig.

        Returns:
            A validated and immutable GameConfig instance.

        Raises:
            ParserError: If the file cannot be read or contains invalid JSON.
        """
        clean_json = self._read_without_comments()
        raw_data = self._decode_json(clean_json)
        return GameConfig.from_dict(raw_data)

    def _validate_path(self) -> None:
        """Verify that the target path exists and has a .json extension.

        Raises:
            ParserError: If any file path constraint is violated.
        """
        if self._filepath.suffix.lower() != ".json":
            raise ParserError(
                f"Invalid file '{self._filepath}': must be a .json file."
            )
        if not self._filepath.exists():
            raise ParserError(
                f"Configuration file not found: '{self._filepath}'."
            )
        if not self._filepath.is_file():
            raise ParserError(
                f"Path is not a regular file: '{self._filepath}'."
            )

    def _read_without_comments(self) -> str:
        """Open the file and read line by line, skipping commented lines.

        Returns:
            A single JSON string ready for json.loads().

        Raises:
            ParserError: If an OS error occurs while reading the file.
        """
        clean_lines: list[str] = []
        in_block_comment = False

        try:
            with self._filepath.open("r", encoding="utf-8") as file_handle:
                for line in file_handle:
                    stripped = line.strip()

                    if in_block_comment:
                        if "*/" in stripped:
                            in_block_comment = False
                            remainder = stripped.split("*/", 1)[1].strip()
                            if remainder and not remainder.startswith(
                                ("#", "//")
                            ):
                                clean_lines.append(
                                    self._strip_inline_comment(remainder)
                                )
                        continue

                    if not stripped or stripped.startswith(("#", "//")):
                        continue

                    if stripped.startswith("/*"):
                        if "*/" not in stripped:
                            in_block_comment = True
                        continue

                    clean_lines.append(self._strip_inline_comment(line))
        except OSError as exc:
            raise ParserError(
                f"Cannot read '{self._filepath}': {exc}"
            ) from exc

        return "\n".join(clean_lines)

    @staticmethod
    def _strip_inline_comment(line: str) -> str:
        """Remove trailing # or // comments outside JSON string literals.

        Args:
            line: A single non-comment line from the configuration file.

        Returns:
            The line content before any inline comment.
        """
        in_string = False
        idx = 0
        length = len(line)

        while idx < length:
            char = line[idx]
            if in_string:
                if char == "\\" and idx + 1 < length:
                    idx += 2
                    continue
                if char == '"':
                    in_string = False
            else:
                if char == '"':
                    in_string = True
                elif char == "#":
                    return line[:idx].rstrip()
                elif char == "/" and idx + 1 < length and line[idx + 1] == "/":
                    return line[:idx].rstrip()
            idx += 1

        return line.rstrip()

    def _decode_json(self, clean_json: str) -> dict[str, Any]:
        """Decode the cleaned text into a root JSON dictionary.

        Args:
            clean_json: JSON text with all comments removed.

        Returns:
            Parsed dictionary of configuration keys and values.

        Raises:
            ParserError: If JSON syntax is invalid or root is not an object.
        """
        try:
            data = json.loads(clean_json)
        except json.JSONDecodeError as exc:
            raise ParserError(
                f"Malformed JSON in '{self._filepath}' "
                f"(line {exc.lineno}, col {exc.colno}): {exc.msg}"
            ) from exc

        if not isinstance(data, dict):
            raise ParserError(
                "Configuration root must be a JSON object ({...})."
            )
        return data