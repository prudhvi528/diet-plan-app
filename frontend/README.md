# Frontend - Next.js with Tailwind & shadcn/ui

## Professional Design System

Built with Next.js 14, Tailwind CSS, and shadcn/ui components. Inspired by LinkedIn and other high-end applications.

## Quick Start

### 1. Install Dependencies
```bash
npm install
```

### 2. Set Up Environment
```bash
cp .env.local.example .env.local
# Edit .env.local with your API URL
```

### 3. Run Development Server
```bash
npm run dev
```

Visit: **http://localhost:3000**

## Features

- ✅ Next.js 14 with App Router
- ✅ Tailwind CSS for styling
- ✅ shadcn/ui components
- ✅ Professional LinkedIn-inspired design
- ✅ Smooth animations and transitions
- ✅ Responsive layout
- ✅ Type-safe API integration

## Project Structure

```
frontend/
├── app/              # Next.js app router pages
│   ├── dashboard/   # Dashboard page
│   ├── generate/    # Plan generator
│   └── onboarding/  # Profile setup
├── components/       # React components
│   ├── ui/          # shadcn/ui components
│   └── layout/      # Layout components
├── lib/             # Utilities and API
└── public/          # Static assets
```

## Design System

- **Colors**: Professional blue primary with neutral grays
- **Typography**: Inter font family
- **Components**: shadcn/ui with custom styling
- **Animations**: Smooth fade-in and hover effects
- **Layout**: Clean, spacious, professional

## API Integration

The frontend connects to the backend API at:
- Development: `http://localhost:8000` (configured in `.env.local`)
- Make sure backend is running before testing

## Build for Production

```bash
npm run build
npm start
```
