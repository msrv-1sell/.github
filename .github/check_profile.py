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
CATALOGUES = {
    "https://gitsell.ru/platform/1sell",
    "https://gitsell.tech/platform/1sell",
}
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\n]+)\)")


def check(filename, other, installer_path, destinations):
    path = PROFILE / filename
    text = path.read_text(encoding="utf-8")
    links = LINK.findall(text)
    installer = BASE + installer_path
    expected = {BASE + x for x in COMMON | destinations} | CATALOGUES | {installer}
    expected.add(BASE + ".github/blob/main/profile/" + other)
    if (not (PROFILE / other).is_file() or sorted(links) != sorted(expected)
            or text.count("https://") != len(expected)):
        raise SystemExit(f"Review the links in {filename}")

    sections = re.split(r"^## .+$", text, flags=re.MULTILINE)
    if (len(sections) < 3 or LINK.findall(sections[1]) != [installer]
            or "`./install.sh`" not in sections[1]):
        raise SystemExit(f"Put the installation guide first in {filename}")
    if set(LINK.findall(sections[2])) != CATALOGUES:
        raise SystemExit(f"Put the regional catalogues after installation in {filename}")

    print(f"{filename}: {len(links)} reviewed destinations")


check("README.md", "README.ru.md", "1sell",
      LOCALIZED | {"1sell-storefront-independent-demo#preview-offline"})
check("README.ru.md", "README.md", "1sell/blob/main/README.ru.md", {
    name + "/blob/main/README.ru.md"
    for name in LOCALIZED | {"1sell-storefront-independent-demo"}
})
