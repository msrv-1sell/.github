"""Check profile navigation against reviewed public destinations, offline."""

from pathlib import Path
import re


BASE = "https://github.com/msrv-1sell/"
PROFILE = Path(__file__).resolve().parents[1] / "profile"
COMMON = {
    "1sell-core#run-locally", "1sell-storefront#run-locally",
    "1sell-admin#start-locally", "1sell-connector-sdk",
}
LOCALIZED = {
    "1sell-registry", "1sell-connector-template",
    "1sell-connector-yookassa", "1sell-connector-cdek",
}


def check(filename, other, destinations):
    path = PROFILE / filename
    text = path.read_text(encoding="utf-8")
    links = re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", text)
    expected = {BASE + x for x in COMMON | destinations}
    expected.add(BASE + ".github/blob/main/profile/" + other)
    if (not (PROFILE / other).is_file() or sorted(links) != sorted(expected)
            or text.count("https://") != len(expected)):
        raise SystemExit(f"Review the links in {filename}")
    print(f"{filename}: {len(links)} reviewed destinations")


check("README.md", "README.ru.md", LOCALIZED | {"1sell-storefront-independent-demo#preview-offline"})
check("README.ru.md", "README.md", {
    name + "/blob/main/README.ru.md"
    for name in LOCALIZED | {"1sell-storefront-independent-demo"}
})
