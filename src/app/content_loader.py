from pathlib import Path

CONTENT_DIR = Path(__file__).parent.parent.parent / "corporation_info"


def _read(filename: str) -> str:
    path = CONTENT_DIR / filename
    return path.read_text(encoding="utf-8") if path.exists() else ""


def _parse_kv(text: str) -> dict[str, str]:
    """# Key → value のペアを辞書として返す"""
    result: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []

    for line in text.splitlines():
        if line.startswith("# "):
            if current_key is not None:
                result[current_key] = "\n".join(buf).strip()
            current_key = line[2:].strip()
            buf = []
        else:
            buf.append(line)

    if current_key is not None:
        result[current_key] = "\n".join(buf).strip()

    return result


def _parse_services(text: str) -> tuple[dict[str, str], list[dict[str, str]]]:
    """# Key → value と ## サービス名 → 説明 を分けて返す"""
    top: dict[str, str] = {}
    services: list[dict[str, str]] = []
    current_key: str | None = None
    current_name: str | None = None
    buf: list[str] = []

    for line in text.splitlines():
        if line.startswith("## "):
            if current_name is not None:
                services.append({"name": current_name, "description": "\n".join(buf).strip()})
            elif current_key is not None:
                top[current_key] = "\n".join(buf).strip()
            current_name = line[3:].strip()
            current_key = None
            buf = []
        elif line.startswith("# "):
            if current_name is not None:
                services.append({"name": current_name, "description": "\n".join(buf).strip()})
                current_name = None
            elif current_key is not None:
                top[current_key] = "\n".join(buf).strip()
            current_key = line[2:].strip()
            buf = []
        else:
            buf.append(line)

    if current_name is not None:
        services.append({"name": current_name, "description": "\n".join(buf).strip()})
    elif current_key is not None:
        top[current_key] = "\n".join(buf).strip()

    return top, services


def load_content() -> dict:
    basic = _parse_kv(_read("basic.md"))
    about = _parse_kv(_read("about.md"))
    contact = _parse_kv(_read("contact.md"))
    services_top, services = _parse_services(_read("services.md"))

    return {
        "basic": basic,
        "about": about,
        "services_top": services_top,
        "services": services,
        "contact": contact,
    }
