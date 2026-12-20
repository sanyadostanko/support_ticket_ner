from src.extractor import extract_mentions


def test_microsoft_office():
    text = "После обновления Microsoft Office до версии 16.0.14332 возникла ошибка"

    result = extract_mentions(text)

    assert result["PRODUCT"] == ["Microsoft Office"]
    assert result["VERSION"] == ["16.0.14332"]


def test_google_chrome():
    text = "После обновления Google Chrome до версии 120.0.6099.110 перестали открываться страницы"

    result = extract_mentions(text)

    assert result["PRODUCT"] == ["Google Chrome"]
    assert result["VERSION"] == ["120.0.6099.110"]


def test_empty_text():
    result = extract_mentions("")

    assert result["PRODUCT"] == []
    assert result["VERSION"] == []


def test_product_case_insensitive():
    text = "После обновления google chrome возникла ошибка"

    result = extract_mentions(text)

    assert result["PRODUCT"] == ["Google Chrome"]