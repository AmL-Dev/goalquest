import { NextResponse } from "next/server";

const BACKEND_URL = process.env.BACKEND_URL || "http://localhost:8000";

export async function POST(
  req: Request,
  { params }: { params: Promise<{ goalId: string }> }
) {
  try {
    const data = await req.json();
    const { answers } = data;

    const { goalId } = await params;

    if (!answers || typeof answers !== "object") {
      return NextResponse.json(
        { error: "Answers are required" },
        { status: 400 }
      );
    }

    try {
      const response = await fetch(
        `${BACKEND_URL}/api/goal/${goalId}/questionnaire-response`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({ answers }),
        }
      );

      if (!response.ok) {
        const error = await response.json().catch(() => ({
          detail: "Failed to submit questionnaire",
        }));
        return NextResponse.json(
          { error: error.detail || "Failed to submit questionnaire" },
          { status: response.status }
        );
      }

      const result = await response.json();
      return NextResponse.json(result);
    } catch (fetchError: any) {
      console.error("Backend connection error:", fetchError);
      return NextResponse.json(
        { 
          error: "Cannot connect to backend server",
          detail: fetchError.message 
        },
        { status: 503 }
      );
    }
  } catch (error) {
    console.error("Error submitting questionnaire:", error);
    return NextResponse.json(
      { error: "Internal server error" },
      { status: 500 }
    );
  }
}

