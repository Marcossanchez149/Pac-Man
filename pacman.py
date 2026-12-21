"""Entry point for the Pac-Man game."""

import sys

from src.parser import Parser, ParserError


def main() -> int:
    """Parse arguments, load configuration, and start the game.

    Returns:
        Exit code (0 on clean exit, 1 on fatal configuration error).
    """
    try:
        config_path = Parser.validate_cli_args(sys.argv)
        parser = Parser(config_path)
        config = parser.parse()
        print(
            f"Config loaded: {config.total_levels} levels, "
            f"{config.lives} lives, seed={config.seed}"
        )
        return 0
    except ParserError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nExecution interrupted.")
        return 0


if __name__ == "__main__":
    sys.exit(main())