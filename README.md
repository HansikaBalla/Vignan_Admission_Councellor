# Voxera — Vignan University AI Admissions Counselor

An inbound/outbound AI voice counselor built on **Sarvam Voice Agents** to answer prospective student and parent queries (courses, fees, hostels, admissions) in English, Telugu, or mixed speech and automatically log qualified leads to Google Sheets via Zapier webhooks.

## Architecture
Caller ↔ **Sarvam Voice Agent (`v7`)** → `save_student_lead` POST Webhook → **Zapier (Catch Hook)** → **Google Sheets (`Vignan Admissions Leads`)**

## Sarvam Product Used
- **Voice Agents** (Agent ID: `Conversatio-e211433f-1e47`)

## Key Features
- Natural bilingual/code-switched conversations (English + Telugu)
- Knowledge Base retrieval for Vignan University Hyderabad programmes, fees, and hostels
- Silent background lead logging via custom API tool (`save_student_lead`) with 5 mapped fields:
  - `student_name`
  - `phone_number`
  - `email` (or `"not provided"`)
  - `preferred_course`
  - `call_summary`
- Human counselor handoff support

## Setup
See `.env.example` for required environment variables if running via the Sarvam API/SDK. Real API keys and webhook URLs are excluded from version control.