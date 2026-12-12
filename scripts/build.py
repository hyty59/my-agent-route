#!/usr/bin/env python3
"""Generate Mihomo YAML and Surge/Loon/Shadowrocket LIST rule-sets from plain text lists."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LISTS = [
    ("direct.txt", "my-direct"),
    ("proxy.txt", "my-proxy"),
    ("reject.txt", "my-reject"),
]


def parse_domains(src: Path) -> list[tuple[str, str]]:
    """Return list of (kind, domain) where kind is 'exact' or 'suffix'."""
    entries: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    if not src.exists():
        return entries
    for raw in src.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if line.startswith("="):
            kind = "exact"
            domain = line[1:].strip().lstrip(".").lower()
        else:
            kind = "suffix"
            domain = line.lstrip("+*.").strip().lower()
        if not domain:
            continue
        item = (kind, domain)
        if item not in seen:
            seen.add(item)
            entries.append(item)
    return entries


def write_mihomo(out: Path, entries: list[tuple[str, str]]) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    if not entries:
        content = "payload: []\n"
    else:
        lines = ["payload:"]
        for kind, domain in entries:
            val = domain if kind == "exact" else f"+.{domain}"
            lines.append(f'  - "{val}"')
        content = "\n".join(lines) + "\n"
    out.write_text(content, encoding="utf-8", newline="\n")


def write_surge(out: Path, entries: list[tuple[str, str]]) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    if not entries:
        content = "# empty\n"
    else:
        lines = []
        for kind, domain in entries:
            rule_type = "DOMAIN" if kind == "exact" else "DOMAIN-SUFFIX"
            lines.append(f"{rule_type},{domain}")
        content = "\n".join(lines) + "\n"
    out.write_text(content, encoding="utf-8", newline="\n")


def main() -> None:
    for src_name, target_stem in LISTS:
        entries = parse_domains(ROOT / src_name)
        write_mihomo(ROOT / "mihomo" / f"{target_stem}.yaml", entries)
        write_surge(ROOT / "surge" / f"{target_stem}.list", entries)
        print(f"{src_name} -> {len(entries)} entries")


if __name__ == "__main__":
    main()
