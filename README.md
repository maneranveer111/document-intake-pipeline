# Document Intake Pipeline

Messy documents in (photos, scans, PDFs), checked and structured data out, delivered reliably to other systems. A human steps in only when the machine is unsure.

## The problem

Small businesses retype data from delivery slips and invoices by hand. It is slow, error-prone ("40" becomes "4O"), and invisible, because nobody knows what was missed.

## How it works

Upload -> OCR -> LLM extraction -> validation -> human review (only if unsure) -> signed webhook delivery with retries.

## Tech stack

- Backend: Python 3.12, FastAPI, PostgreSQL, Redis, Celery
- Document processing: OpenCV, Tesseract, pdfplumber
- LLM: Gemini (behind a swappable interface)
- Frontend: React (Vite)
- Packaging: Docker Compose

## Status

Work in progress. Currently building Milestone 1: accounts, roles, and upload.

## Project structure

- backend/  - FastAPI app, database, pipeline workers
- frontend/ - React app (added after the core loop works)

## Demo, measured results, known limitations

Coming soon.
