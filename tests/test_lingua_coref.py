from lingua_coref import resolve


def test_female_pronoun():
    assert resolve("Alice went home. She was tired.")["she"] == "Alice"


def test_male_pronoun():
    assert resolve("John arrived. He was late.")["he"] == "John"


def test_neutral_pronoun():
    result = resolve("The dog barked. It was loud.")
    assert "it" in result


def test_no_pronoun():
    assert resolve("The sun is bright") == {}
