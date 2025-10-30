"use client";

import type { Question } from "../lib/types";

interface QuestionInputProps {
  question: Question;
  answer: string | string[] | undefined;
  onChange: (value: string) => void;
}

export function QuestionInput({ question, answer, onChange }: QuestionInputProps) {
  if (question.type === "text") {
    return (
      <input
        type="text"
        value={(answer as string) || ""}
        onChange={(e) => onChange(e.target.value)}
        placeholder={question.placeholder}
        required={question.required}
        className="w-full border-0 border-b border-zinc-300 bg-transparent px-0 py-3 text-base text-zinc-900 placeholder-zinc-400 transition-colors focus:border-zinc-900 focus:outline-none dark:border-zinc-700 dark:text-zinc-100 dark:placeholder-zinc-500 dark:focus:border-zinc-300"
      />
    );
  }

  if (question.type === "textarea") {
    return (
      <textarea
        rows={4}
        value={(answer as string) || ""}
        onChange={(e) => onChange(e.target.value)}
        placeholder={question.placeholder}
        required={question.required}
        className="w-full border-0 border-b border-zinc-300 bg-transparent px-0 py-3 text-base text-zinc-900 placeholder-zinc-400 transition-colors focus:border-zinc-900 focus:outline-none dark:border-zinc-700 dark:text-zinc-100 dark:placeholder-zinc-500 dark:focus:border-zinc-300"
      />
    );
  }

  if (question.type === "single_choice" && question.options) {
    return (
      <div className="space-y-2">
        {question.options.map((option) => (
          <label
            key={option}
            className="flex cursor-pointer items-center gap-3 rounded-none border-b border-zinc-200 bg-transparent px-0 py-3 transition-colors hover:border-zinc-900 hover:text-zinc-900 dark:border-zinc-800 dark:hover:border-zinc-300 dark:hover:text-zinc-100"
          >
            <input
              type="radio"
              name={`question-${question.id}`}
              value={option}
              checked={(answer as string) === option}
              onChange={(e) => onChange(e.target.value)}
              className="h-3 w-3 cursor-pointer border-zinc-400 text-zinc-900 focus:ring-zinc-500 dark:border-zinc-600 dark:text-zinc-300"
            />
            <span className="text-sm font-light text-zinc-700 dark:text-zinc-300">
              {option}
            </span>
          </label>
        ))}
      </div>
    );
  }

  if (question.type === "multiple_choice" && question.options) {
    return (
      <div className="space-y-2">
        {question.options.map((option) => (
          <label
            key={option}
            className="flex cursor-pointer items-center gap-3 rounded-none border-b border-zinc-200 bg-transparent px-0 py-3 transition-colors hover:border-zinc-900 hover:text-zinc-900 dark:border-zinc-800 dark:hover:border-zinc-300 dark:hover:text-zinc-100"
          >
            <input
              type="checkbox"
              value={option}
              checked={(answer as string[])?.includes(option) || false}
              onChange={(e) => {
                const current = (answer as string[]) || [];
                if (e.target.checked) {
                  onChange([...current, option] as any);
                } else {
                  onChange(current.filter((v) => v !== option) as any);
                }
              }}
              className="h-3 w-3 cursor-pointer rounded border-zinc-400 text-zinc-900 focus:ring-zinc-500 dark:border-zinc-600 dark:text-zinc-300"
            />
            <span className="text-sm font-light text-zinc-700 dark:text-zinc-300">
              {option}
            </span>
          </label>
        ))}
      </div>
    );
  }

  if (question.type === "slider" && question.options) {
    return (
      <select
        value={(answer as string) || question.options[0]}
        onChange={(e) => onChange(e.target.value)}
        className="w-full border-0 border-b border-zinc-300 bg-transparent px-0 py-3 text-base text-zinc-900 transition-colors focus:border-zinc-900 focus:outline-none dark:border-zinc-700 dark:text-zinc-100 dark:focus:border-zinc-300"
      >
        {question.options.map((option) => (
          <option key={option} value={option}>
            {option}
          </option>
        ))}
      </select>
    );
  }

  return null;
}

