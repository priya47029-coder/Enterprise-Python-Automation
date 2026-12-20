
import logging
from datetime import datetime

from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

from .api import WeatherAPI
from .processor import WeatherProcessor
from .pdf_generator import PDFReportGenerator


logging.basicConfig(
    filename="logs/weather_automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class WeatherScheduler:
    """Schedule automatic weather PDF report generation."""

    def __init__(self, city, hour=9, minute=0):
        self.city = city
        self.hour = hour
        self.minute = minute
        self.scheduler = BlockingScheduler()

    def generate_scheduled_report(self):
        """Fetch weather and generate a PDF report."""

        api = WeatherAPI()

        try:
            logging.info(
                "Starting scheduled report for %s", self.city
            )

            raw_data = api.get_weather(self.city)

            processed_data = WeatherProcessor.process_weather(
                raw_data
            )

            generator = PDFReportGenerator()

            filepath = generator.generate_report(processed_data)

            logging.info(
                "Report generated successfully: %s", filepath
            )

            print(
                f"[{datetime.now()}] Report generated: {filepath}"
            )

        except Exception:
            logging.exception(
                "Scheduled report failed for %s", self.city
            )
            print("Report generation failed. Check the log file.")

        finally:
            api.close()

    def start(self):
        """Start daily scheduled report generation."""

        trigger = CronTrigger(
            hour=self.hour,
            minute=self.minute
        )

        self.scheduler.add_job(
            self.generate_scheduled_report,
            trigger=trigger,
            id="daily_weather_report",
            replace_existing=True
        )

        print(
            f"Weather report scheduled for {self.city} "
            f"daily at {self.hour:02d}:{self.minute:02d}"
        )

        print("Press Ctrl+C to stop the scheduler.")

        try:
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            self.scheduler.shutdown()
            print("Scheduler stopped.")
