
import argparse
import logging
import sys

from .api import WeatherAPI
from .processor import WeatherProcessor
from .pdf_generator import PDFReportGenerator
from .scheduler import WeatherScheduler


def generate_report(city):
    """Fetch weather and generate PDF report."""

    api = WeatherAPI()

    try:
        print(f"\nFetching weather information for {city}...")

        raw_data = api.get_weather(city)

        processed_data = WeatherProcessor.process_weather(
            raw_data
        )

        print("\nWeather information retrieved successfully!")

        print(f"City: {processed_data['city']}")
        print(f"Country: {processed_data['country']}")
        print(f"Temperature: {processed_data['temperature']} °C")
        print(f"Humidity: {processed_data['humidity']} %")
        print(f"Condition: {processed_data['condition']}")

        generator = PDFReportGenerator()

        filepath = generator.generate_report(processed_data)

        print("\nPDF report generated successfully!")
        print(f"Saved location: {filepath}")

        logging.info("PDF generated: %s", filepath)

    except Exception as error:
        logging.exception("Report generation failed")
        print(f"\nError: {error}")
        sys.exit(1)

    finally:
        api.close()


def schedule_report(city, time):
    """Schedule daily weather reports."""

    try:
        hour, minute = map(int, time.split(":"))

        if not (0 <= hour <= 23 and 0 <= minute <= 59):
            raise ValueError

        scheduler = WeatherScheduler(
            city=city,
            hour=hour,
            minute=minute
        )

        scheduler.start()

    except ValueError:
        print("Invalid time. Use HH:MM format, for example 09:00.")
        sys.exit(1)


def main():
    """Main CLI entry point."""

    parser = argparse.ArgumentParser(
        description="Enterprise Weather Automation System"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Generate command
    generate_parser = subparsers.add_parser(
        "generate",
        help="Generate a weather PDF report"
    )

    generate_parser.add_argument(
        "--city",
        required=True,
        help="Enter city name"
    )

    # Schedule command
    schedule_parser = subparsers.add_parser(
        "schedule",
        help="Schedule automatic daily reports"
    )

    schedule_parser.add_argument(
        "--city",
        required=True,
        help="Enter city name"
    )

    schedule_parser.add_argument(
        "--time",
        default="09:00",
        help="Daily report time in HH:MM format"
    )

    args = parser.parse_args()

    if args.command == "generate":
        generate_report(args.city)

    elif args.command == "schedule":
        schedule_report(args.city, args.time)


if __name__ == "__main__":
    main()
