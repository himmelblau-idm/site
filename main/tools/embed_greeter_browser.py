#!/usr/bin/env python3
"""Embed the shared browser preparer in the standalone installer endpoint."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BEGIN = '# BEGIN GREETER_BROWSER_SOURCE\n'
END = '# END GREETER_BROWSER_SOURCE\n'


def embedded_source():
    source = (ROOT / 'tools/greeter_browser.py').read_text().split('\ndef main():')[0]
    assert "'''" not in source
    return BEGIN + "GREETER_BROWSER_SOURCE = r'''" + source + "'''\nexec(GREETER_BROWSER_SOURCE)\n" + END


if __name__ == '__main__':
    path = ROOT / 'docs/install'
    content = path.read_text()
    start = content.index(BEGIN)
    end = content.index(END, start) + len(END)
    path.write_text(content[:start] + embedded_source() + content[end:])
