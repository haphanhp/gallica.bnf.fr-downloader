# Gallica PDF Downloader v2.0 (Optimized)

A lightweight, Dockerized Python tool to download high-resolution documents from Gallica (BnF) using the IIIF API.

## Features
- **Reliable:** Bypasses outdated JSON API issues.
- **Fast:** Direct image streaming and PDF assembly.
- **Docker Ready:** No local Python dependency issues.

## Usage (Docker)
1. Edit `main.py` with your desired `ARK_ID`.
2. Build the image:
   ```bash
   docker build -t gallica-tool .
