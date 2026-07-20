# qr-terminal

Display scannable QR codes directly in your terminal.

![demo](assets/demo.png)

## Install

```bash
uv pip install .
```

Or install globally with uvx/pipx:

```bash
uvx --from . qr "hello"
pipx install .
```

## Usage

```bash
qr "https://example.com"
echo "hello world" | qr
```

## Cross-platform

Works on Linux, macOS, and Windows (Windows Terminal recommended).
