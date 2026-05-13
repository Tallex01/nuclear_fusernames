import random

def main():
    test_get_preference_num_names(monkeypatch)
    test_get_preference_num_end_yes(monkeypatch)
    test_get_preference_num_end_no(monkeypatch)
    test_nuclear_fusion(capsys)

def test_get_preference_num_names(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "5")
    from project import get_preference_num_names
    assert get_preference_num_names() == "5"

def test_get_preference_num_end_yes(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "y")
    from project import get_preference_num_end
    assert get_preference_num_end() == "y"

def test_get_preference_num_end_no(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "n")
    from project import get_preference_num_end
    assert get_preference_num_end() == "n"

def test_nuclear_fusion(capsys):
    from project import nuclear_fusion
    words = ["Robot", "Soup"]
    numbers = ["22b"]
    random.seed(42)
    nuclear_fusion(words, numbers, "2", "y")
    output = capsys.readouterr().out
    assert "Your Nuclear Fusernames are:" in output
    assert output.count('_') == 2

if __name__ == "__main__":
    main()
