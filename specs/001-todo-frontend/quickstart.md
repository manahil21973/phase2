# Quickstart Guide: Frontend UI for Todo Full-Stack Web Application

**Date**: 2026-01-17

## Setup Instructions

### Prerequisites
- Node.js 18+
- npm or yarn
- Git

### Environment Variables
Create a `.env.local` file in the frontend root with:
```
NEXT_PUBLIC_API_BASE_URL=http://localhost:3000/api
NEXT_PUBLIC_JWT_SECRET=your-jwt-secret
NEXTAUTH_URL=http://localhost:3000
```

### Installation Steps
1. Clone the repository
```bash
git clone <repository-url>
cd frontend
```

2. Install dependencies
```bash
npm install
```

3. Run the development server
```bash
npm run dev
```

4. Open http://localhost:3000 to view the application

## Development Workflow

### Running the Application
```bash
npm run dev
```

### Building for Production
```bash
npm run build
npm start
```

### Running Tests
```bash
npm run test
```

## Key Technologies Used

- **Next.js 16+**: Framework with App Router
- **TypeScript**: Type safety
- **Tailwind CSS**: Styling
- **Better Auth**: Authentication system
- **React Server Components**: Data fetching
- **React Client Components**: Interactive elements

## Important Directories

- `/app` - Next.js App Router pages and layouts
- `/components` - Reusable UI components
- `/lib` - Utilities and API client
- `/public` - Static assets

## Getting Started with Development

1. Create a new branch for your feature:
```bash
git checkout -b feature/your-feature-name
```

2. Add your components to the appropriate directories:
   - Pages go in `/app`
   - Shared components go in `/components/ui`
   - Business logic components go in `/components`

3. Create API calls using the centralized client in `/lib/api.ts`

4. Test your changes locally before committing

## Common Commands

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run lint` - Run linter
- `npm run test` - Run tests
- `npm run type-check` - Run TypeScript compiler