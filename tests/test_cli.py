from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_13ccc5():
    raw = [" pulse ", "ledger\n", "  ", "prism"]
    assert process_data(raw) == ["pulse", "ledger", "prism"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
