# GoalQuest Frontend

Clean, elegant Next.js frontend for GoalQuest AI-powered goal planning.

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ installed
- Backend server running (see main project README)

### Setup

1. **Install dependencies**:
```bash
npm install
```

2. **Start backend server** (in project root):
```bash
python main.py
```

3. **Start frontend** (in this directory):
```bash
npm run dev
```

Visit: http://localhost:3000

## 📁 Project Structure

```
goalquest/
├── app/
│   ├── api/                          # Next.js API routes (proxies to backend)
│   │   └── goal/
│   ├── components/                    # React components
│   │   ├── GoalInput.tsx             # Main orchestration component
│   │   ├── GoalForm.tsx              # Initial goal submission form
│   │   ├── QuestionnaireForm.tsx    # Dynamic questionnaire
│   │   ├── SMARTObjective.tsx       # SMART objective display
│   │   ├── QuestionInput.tsx        # Reusable question input
│   │   ├── SubmitButton.tsx         # Submit button with loading
│   │   └── LoadingSpinner.tsx       # Loading animation
│   ├── lib/
│   │   ├── types.ts                  # TypeScript interfaces
│   │   └── api.ts                    # API client functions
│   └── page.tsx                      # Home page
└── package.json
```

## 🏗️ Architecture

### Component Hierarchy
```
GoalInput (Orchestrator)
  ├── GoalForm (Step 1: Initial submission)
  ├── QuestionnaireForm (Step 2: Answer questions)
  │   └── QuestionInput (Reusable input for each question type)
  └── SMARTObjective (Step 3: Display objective & generate plan)
```

### API Layer
- **Client-side**: `lib/api.ts` - Clean API functions
- **Server-side**: `app/api/` - Next.js API routes that proxy to backend

### Separation of Concerns
- **Components**: UI logic only
- **lib/api.ts**: API calls and error handling
- **lib/types.ts**: TypeScript types and interfaces
- **app/api/**: Backend proxy routes

## 🎨 Features

### 1. Progressive User Flow
1. User enters goal
2. AI may ask clarifying questions
3. SMART objective is displayed
4. User can generate action plan

### 2. Dynamic Question Types
- **Text**: Single-line input
- **Textarea**: Multi-line input
- **Single Choice**: Radio buttons
- **Multiple Choice**: Checkboxes
- **Slider**: Dropdown for numeric values

### 3. Error Handling
- Clear error messages
- Backend connection detection
- User-friendly feedback

### 4. Loading States
- Spinner animations
- Disabled buttons during processing
- Progress indicators

## 🛠️ Development

### Adding New Components
1. Create component in `app/components/`
2. Export from component file
3. Import and use in parent component

### Modifying API
- Edit `lib/api.ts` for client-side calls
- Edit `app/api/*/route.ts` for server-side routes

### Styling
- Uses Tailwind CSS
- Dark mode support via class-based toggles
- Responsive design

## 🚢 Deployment

### Vercel (Recommended)

1. **Push to GitHub**
2. **Import to Vercel**
3. **Set Environment Variables**:
   ```env
   BACKEND_URL=https://your-backend-url.vercel.app
   ```
4. **Deploy**

### Environment Variables
- `BACKEND_URL`: Backend FastAPI server URL
  - Local: `http://localhost:8000`
  - Production: Your deployed backend URL

## 📝 Code Quality

- ✅ TypeScript for type safety
- ✅ Separated concerns (components, API, types)
- ✅ Reusable components
- ✅ Error handling
- ✅ Loading states
- ✅ Accessible (proper labels, keyboard navigation)

## 🐛 Troubleshooting

### "Cannot connect to backend server"
**Solution**: Make sure Python backend is running:
```bash
python main.py
```

### CORS errors
**Solution**: Backend should have CORS enabled (it does)

### Type errors
**Solution**: Run `npm install` to ensure all types are installed

## 🎯 Next Steps

- [ ] Add plan visualization component
- [ ] Add milestones timeline
- [ ] Add resources display
- [ ] Add XP tracking visualization
- [ ] Add progress tracking
