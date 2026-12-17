# Number Info API

A small FastAPI backend for an app that needs basic phone-number metadata.

## What it does
- Parses phone numbers
- Formats numbers internationally, nationally, and in E.164 form
- Returns country calling code and region code
- Checks whether a number is possible/valid under numbering-plan metadata
- May return numbering-plan carrier/geographic-description metadata

## What it does NOT do
It does not identify the person who owns a number, reveal private subscriber records or addresses, track live location, or access telecom-company databases.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Open `http://127.0.0.1:8000/docs`.

## Deploy on Railway
1. Push this folder to a GitHub repository.
2. In Railway, create a project and choose **Deploy from GitHub Repo**.
3. Select the repository.
4. Railway will build using the included `Dockerfile`.
5. In the service settings, open **Networking** and generate a public domain.
6. Your app can use `https://YOUR-DOMAIN.up.railway.app`.

Railway provides `PORT` automatically; the Dockerfile uses it.

## API endpoints

### Health check
`GET /health`

### Lookup
`POST /api/lookup`

Example JSON:
```json
{
  "number": "+14155552671"
}
```

For a number without a `+` prefix, provide a region:
```json
{
  "number": "9876543210",
  "default_region": "IN"
}
```

## App integration example (JavaScript)
```javascript
const response = await fetch("https://YOUR-RAILWAY-DOMAIN/api/lookup", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ number: "+14155552671" })
});
const data = await response.json();
console.log(data);
```

Replace the URL with your actual Railway domain. Do not put private API keys or secrets in a mobile app.
