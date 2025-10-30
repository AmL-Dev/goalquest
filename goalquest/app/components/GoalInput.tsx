"use client";

import { useState } from "react";
import type { GoalResponse } from "../lib/types";
import { GoalForm } from "./GoalForm";
import { QuestionnaireForm } from "./QuestionnaireForm";
import { SMARTObjective } from "./SMARTObjective";

export function GoalInput() {
  const [goalResponse, setGoalResponse] = useState<GoalResponse | null>(null);
  const [smartObjective, setSmartObjective] = useState<string | null>(null);

  const handleGoalSubmit = (response: GoalResponse) => {
    setGoalResponse(response);
    if (response.smart_objective) {
      setSmartObjective(response.smart_objective);
    }
  };

  const handleQuestionnaireComplete = (objective: string) => {
    setSmartObjective(objective);
  };

  const handleNewGoal = () => {
    setGoalResponse(null);
    setSmartObjective(null);
  };

  if (smartObjective && goalResponse) {
    return (
      <div className="w-full space-y-6">
        <SMARTObjective objective={smartObjective} goalId={goalResponse.goal_id} />
        <button
          onClick={handleNewGoal}
          className="w-full border border-zinc-300 bg-transparent px-6 py-3 text-sm font-normal tracking-wide text-zinc-700 transition-all duration-300 hover:bg-zinc-50 hover:text-zinc-900 dark:border-zinc-700 dark:text-zinc-300 dark:hover:bg-zinc-800 dark:hover:text-zinc-100"
        >
          Submit Another Goal
        </button>
      </div>
    );
  }

  if (goalResponse?.needs_questionnaire && goalResponse.questionnaire && !smartObjective) {
    return (
      <div className="w-full space-y-6">
        <QuestionnaireForm
          questions={goalResponse.questionnaire}
          goalId={goalResponse.goal_id}
          onComplete={handleQuestionnaireComplete}
        />
        <button
          onClick={handleNewGoal}
          className="w-full border border-zinc-300 bg-transparent px-6 py-3 text-sm font-normal tracking-wide text-zinc-700 transition-all duration-300 hover:bg-zinc-50 hover:text-zinc-900 dark:border-zinc-700 dark:text-zinc-300 dark:hover:bg-zinc-800 dark:hover:text-zinc-100"
        >
          Start Over
        </button>
      </div>
    );
  }

  return <GoalForm onSuccess={handleGoalSubmit} />;
}
