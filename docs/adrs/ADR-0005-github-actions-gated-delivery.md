# ADR-0005: GitHub Actions gated delivery

Status: accepted

CI, Docs and SSOT, Python Matrix, Portwyrm Acceptance, and release are separate workflows with concurrency controls.
The release workflow requires Portwyrm API acceptance for Wyrmctl, along with CI, Docs and SSOT, and the Python Matrix. Stock Nginx Proxy Manager acceptance belongs to npmctl.
