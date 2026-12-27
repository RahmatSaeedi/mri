"""python -m pytest -q companion/appC"""
from appC import check_appendix as A


def test_printed_numbers():
    report = A.run()
    assert len(report.lines) > 150
    assert not report.bad, "\n".join(report.bad)


def test_a_wrong_number_is_found(monkeypatch):
    original, page = A.text, A.text()
    for right, wrong in (("127.73 |", "127.93 |"), ("| 840 |", "| 830 |"), ("$-32.435$", "$32.435$"),
                         ("| 1013 |", "| 1043 |"), ("| 610 |", "| 620 |")):
        assert right in page
        changed = page.replace(right, wrong, 1)
        monkeypatch.setattr(A, "text", lambda path=A.PAGE, p=changed: p if path == A.PAGE else original(path))
        assert A.run().bad, right
        monkeypatch.undo()


def test_number_reader():
    assert A.numbers("$6.06\\times10^{-7}$")[0][0] == 6.06e-7
    assert A.numbers("$-32.435$")[0] == (-32.435, 0.0005)
    assert A.numbers("۹٫۴")[0][0] == 9.4
