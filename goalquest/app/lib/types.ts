export interface Question {
  id: number;
  question: string;
  type: "text" | "textarea" | "single_choice" | "multiple_choice" | "slider";
  options?: string[];
  placeholder?: string;
  required?: boolean;
}

export interface GoalResponse {
  goal_id: string;
  status: string;
  needs_questionnaire: boolean;
  questionnaire?: Question[];
  smart_objective?: string;
}

export interface Milestone {
  id: string;
  title: string;
  description: string;
  resources: Array<{ title: string; url: string; type: string }>;
  deliverable: string;
  due_date: string;
  xp: number;
  completed?: boolean;
}

export interface Plan {
  smart_objective: string;
  milestones: Milestone[];
  total_xp: number;
  estimated_completion: string;
}

