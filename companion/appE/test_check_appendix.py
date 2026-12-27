"""python -m pytest -q companion/appE"""
from appE import check_appendix as A


def test_printed_numbers():
    report = A.run()
    assert len(report.lines) > 400
    assert not report.bad, "\n".join(report.bad)


def test_a_wrong_entry_is_found(monkeypatch):
    original, page = A.text, A.text()
    for right, wrong in (("| 3126 | محاسبه |", "| 3216 | محاسبه |"), ("| 0.353 |", "| 0.383 |"),
                         ("| 1600 | فرض |", "| 1600 | محاسبه |"), ("| 38 (30 تا 50) |", "| 38 (30 تا 57) |"),
                         ("@sec-ch53-k-bench", "@sec-ch53-k-bend"), ("| 8.0 ولت |", "| 9.0 ولت |")):
        assert right in page, right
        changed = page.replace(right, wrong, 1)
        monkeypatch.setattr(A, "text", lambda path=A.PAGE, p=changed: p if path == A.PAGE else original(path))
        try:
            bad = A.run().bad
        except KeyError:                          # an unknown label in the column of lessons
            bad = [right]
        assert bad, right
        monkeypatch.undo()


def test_number_reader():
    assert A.numbers("$-129.7$")[0][0] == -129.7
    assert [v for v, _ in A.numbers("۰٫۶۰ و 12.8؛ 1.88")] == [0.6, 12.8, 1.88]
    assert A.numbers("[M6]{.ltr} با @sec-ch50") == []
