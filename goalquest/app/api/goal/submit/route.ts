import { NextResponse } from "next/server";

const BACKEND_URL = process.env.BACKEND_URL || "http://localhost:8000";

export async function POST(req: Request) {
  try {
    const data = await req.json();
    const { goal, timeframe } = data;

    // Validate input
    if (!goal || typeof goal !== "string") {
      return NextResponse.json(
        { error: "Goal is required" },
        { status: 400 }
      );
    }

    // Call backend API
    try {
      const response = await fetch(`${BACKEND_URL}/api/goal/submit`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          goal: goal.trim(),
          timeframe: timeframe?.trim() || null,
        }),
      });

      if (!response.ok) {
        const error = await response.json().catch(() => ({
          detail: "Failed to submit goal",
        }));
        return NextResponse.json(
          { error: error.detail || "Failed to submit goal" },
          { status: response.status }
        );
      }

      const result = await response.json();
      return NextResponse.json(result);
    } catch (fetchError: any) {
      console.error("Backend connection error:", fetchError);
      return NextResponse.json(
        { 
          error: "Cannot connect to backend server. Please make sure the Python server is running on port 8000.",
          detail: fetchError.message 
        },
        { status: 503 }
      );
    }
  } catch (error) {
    console.error("Error submitting goal:", error);
    return NextResponse.json(
      { error: "Internal server error" },
      { status: 500 }
    );
  }
}

