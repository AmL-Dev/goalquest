# Frontend Setup - GoalQuest Next.js App

## Overview

The frontend is a Next.js 14+ application with a clean, elegant UI for interacting with the GoalQuest API.

## Structure

```
goalquest/
├── app/
│   ├── api/                    # Next.js API routes (proxies to backend)
│   │   ├── goal/
│   │   │   ├── submit/
│   │   │   │   └── route.ts
│   │   │   └── [goalId]/
│   │   │       ├── questionnaire-response/
│   │   │       │   └── route.ts
│   │   │       └── generate-plan/
│   │   │           └── route.ts
│   ├── components/              # React components
│   │   ├── GoalInput.tsx        # Main goal submission form
│   │   ├── SubmitButton.tsx     # Submit button with loading state
│   │   └── LoadingSpinner.tsx   # Loading animation
│   ├── page.tsx                 # Home page
│   ├── layout.tsx               # Root layout
│   └── globals.css              # Global styles
├── .env.local                   # Environment variables (create this)
└── README.md
```

## Setup

1. **Install dependencies** (if not already done):
```bash
cd goalquest
npm install
```

2. **Create environment file**:
```bash
cp .env.example .env.local
```

3. **Configure backend URL**:
Edit `.env.local`:
```env
BACKEND_URL=http://localhost:8000
```

For production (Vercel):
```env
BACKEND_URL=https://your-backend-url.vercel.app
```

4. **Start development server**:
```bash
npm run dev
```

Visit http://localhost:3000

## Features

### 1. Goal Input Form
- Clean text area for goal description
- Optional timeframe input
- Loading states during AI processing
- Error handling

### 2. Dynamic Questionnaire
Automatically renders different question types:
- **Text**: Simple text input
- **Textarea**: Multi-line input for longer answers
- **Single Choice**: Radio buttons
- **Multiple Choice**: Checkboxes
- **Slider**: Dropdown with numeric values

### 3. SMART Objective Display
Shows the generated SMART objective and option to create plan.

### 4. Plan Generation
Button to generate the complete action plan with milestones.

## API Routes

All Next.js API routes proxy to the Python FastAPI backend:

- `POST /api/goal/submit` - Submit initial goal
- `POST /api/goal/[goalId]/questionnaire-response` - Submit questionnaire answers
- `POST /api/goal/[goalId]/generate-plan` - Generate action plan

## Design Principles

1. **Simple & Clean**: Minimal, focused interface
2. **Seamless UX**: Progressive disclosure (goal → questions → objective → plan)
3. **Elegant**: Modern styling with Tailwind CSS
4. **Responsive**: Works on all screen sizes
5. **Accessible**: Proper labels, keyboard navigation

## Component Architecture

### GoalInput Component
Main component managing:
- Goal submission form
- Loading states
- Error handling
- Response routing (questionnaire → objective → plan)

### Sub-Components
- **QuestionnaireDisplay**: Renders questions based on type
- **SMARTObjectiveDisplay**: Shows objective and generate plan button
- **SubmitButton**: Reusable submit button with loading state
- **LoadingSpinner**: Spinning animation for loading states

## Customization

### Styling
Uses Tailwind CSS. Modify classes in components to change:
- Colors: `zinc-900`, `zinc-50`, etc.
- Spacing: `py-4`, `space-y-6`, etc.
- Borders: `rounded-lg`, `border-zinc-300`

### Question Types
Add new question types in `GoalInput.tsx`:
```typescript
if (question.type === "custom_type") {
  // Your custom rendering logic
}
```

## Deployment to Vercel

1. **Connect repository** to Vercel
2. **Set environment variables**:
   - `BACKEND_URL`: Your FastAPI backend URL
3. **Deploy**: Vercel will auto-deploy on push

### Environment Variables
```env
BACKEND_URL=https://your-backend.vercel.app
```

## Development Tips

- Use React DevTools to debug component state
- Check Network tab for API requests
- Look at terminal for backend logs
- Hot reload works for all changes

## Testing

Test the complete flow:
1. Submit a goal
2. Answer questionnaire (if needed)
3. Review SMART objective
4. Generate plan

## Next Steps

- [ ] Add plan display component
- [ ] Add milestones visualization
- [ ] Add progress tracking
- [ ] Add resources display
- [ ] Add XP visualization
- [ ] Add calendar view


