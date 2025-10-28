# Question Types and Response Parsing

## Overview

GoalQuest now properly extracts and returns questions from the AI agent responses, supporting multiple question types for better user interaction.

## Implementation Changes

### 1. Enhanced Data Models (`models.py`)

Added `QuestionType` enum and updated `Question` model:

```python
class QuestionType(str, Enum):
    TEXT = "text"                    # Simple text input
    MULTIPLE_CHOICE = "multiple_choice"  # Checkboxes
    SINGLE_CHOICE = "single_choice"     # Radio buttons
    SLIDER = "slider"                  # Number slider
    TEXTAREA = "textarea"              # Long text answer

class Question(BaseModel):
    id: int
    question: str
    type: QuestionType = QuestionType.TEXT
    options: Optional[List[str]] = None  # For multiple/single choice
    placeholder: Optional[str] = None    # Helper text
    required: bool = True
```

### 2. JSON Parsing Logic (`main.py`)

The system now:
- ✅ Extracts JSON from agent responses using regex
- ✅ Handles both ````json` blocks and bare JSON objects
- ✅ Parses `needs_questionnaire`, `questions`, and `smart_objective` fields
- ✅ Converts questions to proper format with types and options
- ✅ Falls back gracefully on parse errors

### 3. Enhanced Agent Instructions (`clarification_team.py`)

Updated questionnaire generator to create different question types:

```python
"""
Create questions with appropriate types based on what information is needed:

- TEXT: Simple one-line answers
- TEXTAREA: Longer explanations or descriptions
- MULTIPLE_CHOICE: When multiple valid answers exist
- SINGLE_CHOICE: When only one answer is valid
- SLIDER: For numeric ranges (hours, percentage, etc.)
"""
```

## Question Type Examples

### 1. Text Input (Simple)
```json
{
  "id": 1,
  "question": "What is your current proficiency level?",
  "type": "text",
  "placeholder": "e.g., Beginner, Intermediate, Advanced"
}
```

### 2. Textarea (Long Answer)
```json
{
  "id": 2,
  "question": "Describe your learning goals in detail",
  "type": "textarea",
  "placeholder": "Provide a comprehensive description"
}
```

### 3. Multiple Choice (Checkboxes)
```json
{
  "id": 3,
  "question": "What areas do you want to focus on?",
  "type": "multiple_choice",
  "options": ["Data Science", "Web Development", "Machine Learning", "Automation"],
  "placeholder": "Select all that apply"
}
```

### 4. Single Choice (Radio Buttons)
```json
{
  "id": 4,
  "question": "How many hours per week can you commit?",
  "type": "single_choice",
  "options": ["5 hours", "10 hours", "15 hours", "20+ hours"]
}
```

### 5. Slider (Number Range)
```json
{
  "id": 5,
  "question": "What percentage of Python mastery do you want to achieve?",
  "type": "slider",
  "options": [0, 25, 50, 75, 100],
  "placeholder": "Drag to select percentage"
}
```

## API Response Format

### Submit Goal Response

```json
{
  "goal_id": "abc-123",
  "status": "pending_clarification",
  "needs_questionnaire": true,
  "questionnaire": [
    {
      "id": 1,
      "question": "What is your current proficiency level?",
      "type": "text",
      "required": true
    },
    {
      "id": 2,
      "question": "What areas do you want to focus on?",
      "type": "multiple_choice",
      "options": ["Data Science", "Web Development", "Machine Learning"],
      "required": true
    }
  ],
  "smart_objective": null
}
```

### When Objective Ready

```json
{
  "goal_id": "abc-123",
  "status": "objective_ready",
  "needs_questionnaire": false,
  "questionnaire": null,
  "smart_objective": "Complete a Python web application using Flask within 3 months, demonstrating proficiency in backend development, database integration, and API design."
}
```

## Frontend Integration

### Rendering Different Question Types

```javascript
function renderQuestion(question) {
  switch(question.type) {
    case "text":
      return <TextInput {...question} />
    
    case "textarea":
      return <TextArea {...question} />
    
    case "multiple_choice":
      return (
        <CheckboxGroup>
          {question.options.map(option => 
            <Checkbox key={option} value={option} />
          )}
        </CheckboxGroup>
      )
    
    case "single_choice":
      return (
        <RadioGroup>
          {question.options.map(option =>
            <Radio key={option} value={option} />
          )}
        </RadioGroup>
      )
    
    case "slider":
      return <Slider min={0} max={100} {...question} />
  }
}
```

## How It Works

1. **User submits goal** → Agent analyzes if clarification is needed
2. **Agent determines** → Returns JSON with `needs_questionnaire` and `questions`
3. **System parses** → Extracts JSON from response content
4. **API returns** → Formatted questions with types and options
5. **Frontend renders** → Appropriate input components based on type

## Benefits

✅ **Flexible Questions**: Different types suit different information needs  
✅ **Better UX**: Radio buttons for mutually exclusive options  
✅ **Validation Ready**: Frontend can validate based on type  
✅ **Type Safety**: Proper typing for options and placeholders  
✅ **Progressive Enhancement**: Simple text inputs to complex sliders  

## Testing

Test the question extraction:

```bash
# Submit a goal
curl -X POST http://localhost:8000/api/goal/submit \
  -H "Content-Type: application/json" \
  -d '{"goal": "Learn Python", "timeframe": "3 months"}'

# Response will include formatted questions with types
```

The system now properly extracts and returns structured questions with appropriate input types for better user interaction! 🎯

