import OpenAI from "openai";
import { NextResponse } from "next/server";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

type Payload = {
  tone?: "Romantic" | "Formal" | "Fun";
  names?: string;
  eventDate?: string;
  eventTime?: string;
  locationName?: string;
};

export async function POST(req: Request) {
  const body = (await req.json()) as Payload;
  const tone = body.tone ?? "Romantic";

  if (!process.env.OPENAI_API_KEY) {
    return NextResponse.json({
      text: "Add OPENAI_API_KEY to your environment to enable AI generation."
    });
  }

  const client = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });
  const prompt = `Write a concise invitation message in a ${tone} tone.
Names: ${body.names || "the couple"}
Date: ${body.eventDate || "to be announced"}
Time: ${body.eventTime || "to be announced"}
Location: ${body.locationName || "to be announced"}
Keep it warm and elegant. 50-90 words.`;

  try {
    const completion = await client.chat.completions.create({
      model: "gpt-4o-mini",
      messages: [{ role: "user", content: prompt }],
      temperature: 0.8
    });
    const text = completion.choices[0]?.message?.content?.trim();
    return NextResponse.json({ text: text || "No response generated." });
  } catch {
    return NextResponse.json(
      { error: "Could not generate invitation text right now." },
      { status: 500 }
    );
  }
}