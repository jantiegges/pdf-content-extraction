import argparse
import sys
import json
import logging


def setup_logging(verbose: bool, log_file: str = "app.log"):

    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(log_file, mode="w"),
        ],
    )


def parse_args():

    parser = argparse.ArgumentParser(
        description="Template with argparse, logging to file,"
        " and complex argument types."
    )

    parser.add_argument(
        "-i", "--input", type=str, required=True, help="Path to the input file"
    )
    parser.add_argument(
        "-o",
        "--output",
        type=str,
        default="output.txt",
        help="Output file path",
    )

    parser.add_argument(
        "--verbose", action="store_true", help="Enable verbose logging"
    )
    parser.add_argument(
        "--logfile", type=str, default="app.log", help="Log file path"
    )

    parser.add_argument(
        "--items", nargs="+", type=int, default=[], help="List of integers"
    )
    parser.add_argument(
        "--coords",
        nargs=2,
        type=float,
        metavar=("X", "Y"),
        help="Tuple of two floats",
    )
    parser.add_argument(
        "--config",
        type=json.loads,
        default={},
        help="JSON string for config dict",
    )

    return parser.parse_args()


def main():
    args = parse_args()
    setup_logging(args.verbose, args.logfile)

    logging.info("Script started")
    logging.debug(f"Arguments received: {args}")

    try:
        with open(args.input, "r") as infile:
            data = infile.read()
        logging.debug("Input file read successfully")

        processed = data.upper()

        if args.items:
            processed += f"\nItems: {args.items}"
            logging.debug(f"Items added: {args.items}")

        if args.coords:
            processed += f"\nCoordinates: {args.coords}"
            logging.debug(f"Coordinates added: {args.coords}")

        if args.config:
            processed += f"\nConfig: {args.config}"
            logging.debug(f"Config added: {args.config}")

        with open(args.output, "w") as outfile:
            outfile.write(processed)
        logging.info(f"Output written to {args.output}")

    except Exception:
        logging.error("An exception occurred:", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
