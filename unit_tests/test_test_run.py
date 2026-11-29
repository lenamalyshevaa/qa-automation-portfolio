import pytest
from run_results import TestRun

#тесты для класса TestRun из задачи 8 
# фикстура run, которая возвращает прогон с тремя результатами: passed, failed, skipped;
# test_summary: сводка совпадает с ожидаемым словарём;
# test_failed: список упавших;
# parametrize на add_result с неверными статусами ("broken", "", "PASSED"), каждый через pytest.raises с match;
# test_success_rate_empty: пустой прогон даёт 0.


list_of_tests = (('first', 'failed'), ('second', 'skipped'), ('third', 'passed'))

@pytest.fixture
def run():
    r = TestRun()
    for name, status in list_of_tests:
        r.add_result(name, status)
    return r

def test_summary(run):
    assert run.summary() == {'failed': 1, 'skipped': 1, 'passed':1}

def test_failed(run):
    assert run.failed() == ['first']

@pytest.mark.parametrize('status',['', 'broken', 'PASSED'])
def test_param_add_result(run, status):
    with pytest.raises(ValueError, match="wrong status"):
        run.add_result('test_x', status)

def test_success_rate_empty():
    empty_run = TestRun()
    assert empty_run.success_rate() == 0