"use client";

import { useState } from "react";
import type { Question } from "../lib/types";
import { submitQuestionnaire } from "../lib/api";
import { QuestionInput } from "./QuestionInput";
import { LoadingSpinner } from "./LoadingSpinner";

interface QuestionnaireFormProps {
  questions: Question[];
  goalId: string;
  onComplete: (smartObjective: string) => void;
}

export function QuestionnaireForm({ questions, goalId, onComplete }: QuestionnaireFormProps) {
  const [answers, setAnswers] = useState<Record<number, string | string[]>>({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleAnswerChange = (questionId: number, value: string | string[]) => {
    setAnswers((prev) => ({
      ...prev,
      [questionId]: value,
    }));
  };

  const handleSubmit = async () => {
    setError(null);
    setLoading(true);

    try {
      const data = await submitQuestionnaire(goalId, answers);
      if (data.smart_objective) {
        onComplete(data.smart_objective);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "An error occurred");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="border-l-2 border-zinc-400 bg-zinc-50/50 py-3 pl-4 text-sm dark:border-zinc-600 dark:bg-zinc-900/30">
        <p className="font-light text-zinc-700 dark:text-zinc-300">
          We need a bit more information to create your personalized plan.
        </p>
      </div>

      <div className="space-y-6">
        {questions.map((question) => (
          <div key={question.id} className="space-y-2">
            <label className="block text-sm font-normal tracking-wide text-zinc-900 dark:text-zinc-100">
              {question.question}
            </label>
            <QuestionInput
              question={question}
              answer={answers[question.id]}
              onChange={(value) => handleAnswerChange(question.id, value)}
            />
          </div>
        ))}
      </div>

      {error && (
        <div className="border-l-2 border-red-500 bg-red-50/50 py-3 pl-4 text-sm text-red-700 dark:bg-red-950/20 dark:text-red-400">
          <p className="font-normal">{error}</p>
        </div>
      )}

      <button
        onClick={handleSubmit}
        disabled={loading}
        className="group w-full border border-zinc-900 bg-transparent px-6 py-4 text-sm font-normal tracking-wide text-zinc-900 transition-all duration-500 hover:bg-zinc-900 hover:text-white focus:outline-none focus:ring-2 focus:ring-zinc-500 focus:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 dark:border-zinc-300 dark:text-zinc-100 dark:hover:bg-zinc-300 dark:hover:text-zinc-900"
      >
        {loading ? (
          <span className="flex items-center justify-center gap-3">
            <span className="h-1 w-1 animate-pulse rounded-full bg-zinc-900 dark:bg-zinc-300" />
            <span>Processing...</span>
          </span>
        ) : (
          <span className="inline-flex items-center gap-2">
            Continue
            <span className="opacity-0 transition-opacity group-hover:opacity-100">→</span>
          </span>
        )}
      </button>
    </div>
  );
}

