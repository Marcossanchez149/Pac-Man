from dataclasses import dataclass
from typing import ClassVar, Any
from src.clases.LevelConfig import LevelConfig


@dataclass(frozen=True)
class GameConfig:
    """Immutable configuration container with fault-tolerant parsing.

    Attributes:
        highscore_filename: Path to the persistent highscores JSON file.
        levels: Tuple of validated level configurations (minimum 10).
        lives: Starting number of player lives.
        pacgum: Target pacgum density or count parameter.
        points_per_pacgum: Points awarded per standard pacgum.
        points_per_super_pacgum: Points awarded per super-pacgum.
        points_per_ghost: Points awarded per edible ghost eaten.
        seed: Fixed seed used to generate the first level.
        level_max_time: Time limit per level in seconds.
    """

    MIN_LEVELS: ClassVar[int] = 10
    DEFAULT_HIGHSCORE_FILE: ClassVar[str] = "highscores.json"
    DEFAULT_LIVES: ClassVar[int] = 3
    DEFAULT_PACGUM: ClassVar[int] = 42
    DEFAULT_POINTS_PACGUM: ClassVar[int] = 10
    DEFAULT_POINTS_SUPER: ClassVar[int] = 50
    DEFAULT_POINTS_GHOST: ClassVar[int] = 200
    DEFAULT_SEED: ClassVar[int] = 42
    DEFAULT_MAX_TIME: ClassVar[int] = 90

    highscore_filename: str = DEFAULT_HIGHSCORE_FILE
    levels: tuple[LevelConfig, ...] = tuple(
        LevelConfig() for _ in range(MIN_LEVELS)
    )
    lives: int = DEFAULT_LIVES
    pacgum: int = DEFAULT_PACGUM
    points_per_pacgum: int = DEFAULT_POINTS_PACGUM
    points_per_super_pacgum: int = DEFAULT_POINTS_SUPER
    points_per_ghost: int = DEFAULT_POINTS_GHOST
    seed: int = DEFAULT_SEED
    level_max_time: int = DEFAULT_MAX_TIME

    @property
    def total_levels(self) -> int:
        """Return the total number of configured levels.

        Returns:
            Count of levels in the game.
        """
        return len(self.levels)

    def get_level(self, index: int) -> LevelConfig:
        """Retrieve the configuration for a zero-based level index.

        Args:
            index: Zero-based level index.

        Returns:
            The corresponding LevelConfig, or the last level if out of range.
        """
        if index < 0:
            return self.levels[0]
        if index >= len(self.levels):
            return self.levels[-1]
        return self.levels[index]

    @classmethod
    def from_dict(cls, raw_data: dict[str, Any]) -> "GameConfig":
        """Build a validated GameConfig from a raw JSON dictionary.

        Missing or invalid values are clamped to safe defaults with warning
        logs. Unknown keys are silently ignored.

        Args:
            raw_data: Dictionary parsed from the JSON configuration file.

        Returns:
            A validated and immutable GameConfig instance.
        """
        return cls(
            highscore_filename=cls.parse_str(
                raw_data,
                "highscore_filename",
                cls.DEFAULT_HIGHSCORE_FILE,
            ),
            levels=cls.parse_levels(raw_data),
            lives=cls.parse_int(
                raw_data, "lives", cls.DEFAULT_LIVES, 1, 99
            ),
            pacgum=cls.parse_int(
                raw_data, "pacgum", cls.DEFAULT_PACGUM, 1, 100
            ),
            points_per_pacgum=cls.parse_int(
                raw_data,
                "points_per_pacgum",
                cls.DEFAULT_POINTS_PACGUM,
                1,
                10_000,
            ),
            points_per_super_pacgum=cls.parse_int(
                raw_data,
                "points_per_super_pacgum",
                cls.DEFAULT_POINTS_SUPER,
                1,
                50_000,
            ),
            points_per_ghost=cls.parse_int(
                raw_data,
                "points_per_ghost",
                cls.DEFAULT_POINTS_GHOST,
                1,
                100_000,
            ),
            seed=cls.parse_int(
                raw_data, "seed", cls.DEFAULT_SEED, 0, 2_147_483_647
            ),
            level_max_time=cls.parse_int(
                raw_data,
                "level_max_time",
                cls.DEFAULT_MAX_TIME,
                10,
                3_600,
            ),
        )

    @classmethod
    def parse_str(
        cls,
        data: dict[str, Any],
        key: str,
        default: str,
    ) -> str:
        """Extract and validate a non-empty string field.

        Args:
            data: Source configuration dictionary.
            key: Configuration key to inspect.
            default: Fallback value when missing or invalid.

        Returns:
            Validated non-empty string.
        """
        if key not in data:
            cls._warn(f"Missing '{key}', using default ('{default}').")
            return default

        value = data[key]
        if not isinstance(value, str) or not value.strip():
            cls._warn(
                f"Invalid value for '{key}', using default ('{default}')."
            )
            return default

        return value.strip()

    @classmethod
    def parse_int(
            cls,
            data: dict[str, Any],
            key: str,
            default: int,
            min_val: int,
            max_val: int,
            ) -> int:
        """Extract, type-check, and clamp an integer field.

            Args:
                data: Source configuration dictionary.
                key: Configuration key to inspect.
                default: Fallback value when missing or wrong type.
                min_val: Inclusive lower bound.
                max_val: Inclusive upper bound.

            Returns:
                Validated and clamped integer.
        """
        if key not in data:
            cls._warn(f"Missing '{key}', using default ({default}).")
            return default

        value = data[key]
        if isinstance(value, bool) or not isinstance(value, int):
            cls._warn(
                f"Invalid type for '{key}' ({type(value).__name__}), "
                f"using default ({default})."
            )
            return default

        if value < min_val:
            cls._warn(
                f"'{key}' ({value}) below minimum, clamped to {min_val}."
            )
            return min_val

        if value > max_val:
            cls._warn(
                f"'{key}' ({value}) above maximum, clamped to {max_val}."
            )
            return max_val

        return value

    @classmethod
    def parse_levels(cls, data: dict[str, Any]) -> tuple[LevelConfig, ...]:
        """Parse and validate the level array, enforcing at least 10 levels.

            Accepts either 'levels' or 'level' as the JSON array key.

            Args:
                data: Root configuration dictionary.

            Returns:
                Tuple of validated LevelConfig instances.
            """
        raw_levels = data.get("levels")
        if raw_levels is None and "level" in data:
            raw_levels = data["level"]

        if not isinstance(raw_levels, list):
            cls._warn(
                f"Missing or invalid 'levels' array; generating "
                f"{cls.MIN_LEVELS} default levels."
            )
            return tuple(LevelConfig() for _ in range(cls.MIN_LEVELS))

        parsed: list[LevelConfig] = []
        for idx, entry in enumerate(raw_levels):
            if not isinstance(entry, dict):
                cls._warn(
                    f"Level {idx + 1} is not an object; using defaults."
                )
                parsed.append(LevelConfig())
                continue

            width = cls.parse_int(
                entry,
                "width",
                LevelConfig.DEFAULT_SIZE,
                LevelConfig.MIN_SIZE,
                LevelConfig.MAX_SIZE,
            )
            height = cls.parse_int(
                entry,
                "height",
                LevelConfig.DEFAULT_SIZE,
                LevelConfig.MIN_SIZE,
                LevelConfig.MAX_SIZE,
            )
            parsed.append(LevelConfig(width=width, height=height))

        while len(parsed) < cls.MIN_LEVELS:
            cls._warn(
                f"Fewer than {cls.MIN_LEVELS} levels defined; padding level "
                f"{len(parsed) + 1} with defaults."
            )
            parsed.append(LevelConfig())

        return tuple(parsed)
