import report

if __name__ == "__main__":

    results = report.load_results("results.json")

    if results is not None:
        print(f'Всего: {len(results)}, {", ".join([f"{key}: {value}" for key, value in report.count_by_status(results).items()])}')
        print(f'Упали: {", ".join(report.failed_names(results))}')
        print(f'Самый долгий: {report.slowest(results)["name"]} ({report.slowest(results)["duration"]} с)')