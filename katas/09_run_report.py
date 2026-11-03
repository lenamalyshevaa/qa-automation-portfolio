import run_results

run = run_results.TestRun()

run.add_result("test_login", "passed")
run.add_result("test_payment", "failed")
run.add_result("test_export", "skipped")

print(run.summary())
print(run.failed())
print(run.success_rate())
print(run.report())

try:
    run.add_result("test_x", "broken")
except ValueError as e:
    print("Поймали:", e)

