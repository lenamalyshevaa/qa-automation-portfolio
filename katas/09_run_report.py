import run_results


# в этом файле условие ничего не меняет, так как его я запускаю всегда напрямую
# оно здесь потому что я перенесла варианты использования из run_results
if __name__ == "__main__":
    run = run_results.TestRun()

    run.add_result("test_login", "passed")
    run.add_result("test_payment", "failed")
    run.add_result("test_export", "skipped")
    run.add_result("test_logout", "passed")

    print(run.summary())
    print(run.failed())
    print(run.success_rate())
    print(run.report())

    try:
        run.add_result("test_x", "broken")
    except ValueError as e:
        print("Поймали:", e)

