import argparse
import sys
from csv import DictReader
from collections import defaultdict
from tabulate import tabulate
from abc import ABC, abstractmethod


class Report(ABC):
    @abstractmethod
    def generate_report(self, data):
        pass


class PerformanceReport(Report):
    def generate_report(self, data):
        """
        Генерирует отчет по эффективности сотрудников.
        """
        stats = defaultdict(lambda: {"sum": 0, "count": 0})
        for row in data:
            position = row["position"]
            value = float(row["performance"])
            stats[position]["sum"] += value
            stats[position]["count"] += 1

        result = [
            [pos, round(stat["sum"] / stat["count"], 2)] for pos, stat in stats.items()
        ]
        return sorted(result, key=lambda r: r[1], reverse=True)


class ReportFactory:
    # Используем классовый метод для создания фабрики без экземпляра
    REPORTS = {
        "performance": PerformanceReport,
    }

    @classmethod
    def get_report(cls, report_name):
        report_cls = cls.REPORTS.get(report_name)
        if report_cls is None:
            print(f"Ошибка: Неизвестный отчёт {report_name}")
            print("Проверьте корректность вводимых данных")
            sys.exit(1)
        return report_cls()


class CSVReader:
    @staticmethod
    def read_csv_file(file_paths):
        data = []
        for file_path in file_paths:
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    data.extend(DictReader(f))
            except FileNotFoundError:
                print(f"Ошибка: Файл {file_path} не найден")
                print("Проверьте корректность вводимых данных")
                sys.exit(1)
        return data


class MainApp:
    def __init__(self):
        self.parser = argparse.ArgumentParser(exit_on_error=False)
        self.parser.add_argument("--files", nargs="+", required=True)
        self.parser.add_argument(
            "--report", type=str, required=False, default="performance"
        )

    def run(self):
        try:
            args = self.parser.parse_args()
        except argparse.ArgumentError:
            print("Ошибка: Некорректные аргументы")
            print('Проверьте, что все аргументы начинаются с "--"')
            print("Пример: --files filename.csv --report name_of_report")
            sys.exit(1)

        data = CSVReader.read_csv_file(args.files)
        report_instance = ReportFactory.get_report(args.report)
        result = report_instance.generate_report(data)

        headers = ["position", args.report]
        print(
            tabulate(
                result,
                headers=headers,
                tablefmt="simple",
                showindex=range(1, len(result) + 1),
                stralign="left",
                numalign="right",
            )
        )


if __name__ == "__main__":
    app = MainApp()
    app.run()
