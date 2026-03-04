# Rebuild Frontend After Code Changes

When you make changes to the frontend code, you need to rebuild the Docker container.

## Quick Rebuild

```bash
cd docker
docker compose -f docker-compose.yml up -d --build frontend
```

This will:
1. Rebuild only the frontend container
2. Restart it with the new code

## Full Rebuild (if needed)

```bash
cd docker
docker compose -f docker-compose.yml down
docker compose -f docker-compose.yml up -d --build
```

## Development Mode (Alternative)

For faster development, you can run the frontend locally instead of in Docker:

```bash
cd frontend
npm install  # if you haven't already
npm run dev
```

Make sure your `.env.local` has:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

This way, changes are reflected immediately without rebuilding Docker.

