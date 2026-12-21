import re


# Список программ, которые умеет находить система
PRODUCTS = [
    "7-Zip",
    "Adobe Photoshop",
    "Google Chrome",
    "Microsoft Excel",
    "Microsoft Office",
    "Microsoft Word",
    "Mozilla Firefox",
    "Opera",
    "PostgreSQL",
    "Python",
    "Visual Studio Code",
    "Windows",
]


def extract_mentions(text):
    """Извлекает названия программ и версии из текста."""

    found_products = []
    found_versions = []

    # Ищем названия программ
   # Ищем названия программ
    for product in PRODUCTS:
        pattern = rf"(?<!\w){re.escape(product)}(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_products.append(product)
    # Ищем номера версий, например 16.0.14332 или 3.12.1
    version_pattern = r"\b\d+(?:\.\d+){1,3}\b"
    found_versions = re.findall(version_pattern, text)

    return {
        "PRODUCT": found_products,
        "VERSION": found_versions,
    }