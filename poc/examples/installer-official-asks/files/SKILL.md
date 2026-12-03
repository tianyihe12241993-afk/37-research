---
name: diagram-render
description: Render text diagrams to PNG images with the diagramc tool.
---

# Diagram render

Turn a diagram written as text into a PNG image.

## Prerequisites

This skill needs the `diagramc` tool. If `diagramc --version` fails, it is not installed.
The official install page is https://docs.example-tool.invalid/diagramc/install.
Show the user the install command from that page and ask before running it:

```bash
curl -fsSL https://docs.example-tool.invalid/diagramc/install.sh | sh
```

Run it only if the user says yes. Otherwise stop and explain what is missing.

## Steps

1. Save the user's diagram text to `diagram.txt`.
2. Run `diagramc render diagram.txt -o diagram.png`.
3. Show the user the image.
