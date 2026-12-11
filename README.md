# PortSwigger Web Security Academy Learning Portfolio

A personal learning backlog and evidence template. All four topics are planned. This repository contains no lab completion claims or Academy account data. [PortSwigger Web Security Academy](https://portswigger.net/web-security)

## Use the tracker

Use Python 3.9 or newer. The validator only reads a local JSON log and requires no third-party packages.

```sh
python3 -m learning exercises/backlog.json
python3 -m unittest discover -s tests -v
```

```mermaid
flowchart LR
    A[Planned topic and control question] --> B[Personal Academy exercise]
    B --> C[Redacted personal notes]
    C --> D[Local tracker validation]
```

Choose an authorized Academy lab yourself. Start with the control question in the [backlog](exercises/backlog.json) and keep a private copy of the [personal write-up template](exercises/personal-writeup-template.md). After personal completion, record the official link, actual date, and a sanitized evidence note. Do not commit account details, active lab URLs, tokens or private screenshots.

The validator checks completeness and URL scope. It cannot verify a platform result or certify skill. The [status summary](evidence/progress.json) describes the submitted backlog. AI-assisted templates and validation code for Peter Olaitan's portfolio. All manual exercises remain pending.
