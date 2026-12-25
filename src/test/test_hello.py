import pytest

from have_not_decided_yet.hello import format_greeting, main


def test_format_greeting() -> None:
    assert format_greeting("World") == "Hello World!"

def test_main(capsys: pytest.CaptureFixture[str]) -> None:
    main()
    captured = capsys.readouterr()
    assert captured.out.strip() == "Hello World!"