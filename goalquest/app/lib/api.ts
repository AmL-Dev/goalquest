import type { GoalResponse } from "./types";

const API_BASE = "/api/goal";

export async function submitGoal(goal: string, timeframe?: string): Promise<GoalResponse> {
  const res = await fetch(`${API_BASE}/submit`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      goal: goal.trim(),
      timeframe: timeframe?.trim() || null,
    }),
  });

  if (!res.ok) {
    const error = await res.json().catch(() => ({ error: "Failed to submit goal" }));
    throw new Error(error.error || error.detail || "Failed to submit goal");
  }

  return res.json();
}

export async function submitQuestionnaire(goalId: string, answers: Record<number, string | string[]>): Promise<GoalResponse> {
  const res = await fetch(`${API_BASE}/${goalId}/questionnaire-response`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ answers }),
  });

  if (!res.ok) {
    const error = await res.json().catch(() => ({ error: "Failed to submit questionnaire" }));
    throw new Error(error.error || error.detail || "Failed to submit questionnaire");
  }

  return res.json();
}

export async function generatePlan(goalId: string): Promise<any> {
  const res = await fetch(`${API_BASE}/${goalId}/generate-plan`, {
    method: "POST",
  });

  if (!res.ok) {
    const error = await res.json().catch(() => ({ error: "Failed to generate plan" }));
    throw new Error(error.error || error.detail || "Failed to generate plan");
  }

  return res.json();
}


