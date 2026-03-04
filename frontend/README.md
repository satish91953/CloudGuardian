# CloudGuardian Frontend

Next.js frontend for CloudGuardian AI DevOps Agent.

## Features

- Next.js 14 with App Router
- TypeScript for type safety
- Tailwind CSS for styling
- React Query for server state
- React Hook Form for forms
- Zod for validation

## Setup

1. Install dependencies:
```bash
npm install
```

2. Set up environment variables:
```bash
cp .env.example .env.local
# Edit .env.local with your configuration
```

3. Run development server:
```bash
npm run dev
```

Visit http://localhost:3000

## Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint
- `npm run type-check` - Run TypeScript type checking
- `npm run format` - Format code with Prettier
- `npm run test` - Run tests
- `npm run test:e2e` - Run E2E tests

## Project Structure

- `src/app/` - Next.js app router pages
- `src/components/` - React components
- `src/hooks/` - Custom React hooks
- `src/services/` - API services
- `src/lib/` - Utilities
- `src/types/` - TypeScript types

