import { summarizeShort, summarizeLong } from "../summarize";
import { answerQuestion, answerViaConverse } from "../answer";
import { log } from "../utils/log";

export interface ApiRequest {
  path: string;
  body: { text?: string; question?: string; mode?: "short" | "long" };
}

export interface ApiResponse {
  status: number;
  body: unknown;
}

export async function handleApi(req: ApiRequest): Promise<ApiResponse> {
  log.info("api request", { path: req.path });
  try {
    if (req.path === "/summarize" && req.body.text) {
      const result =
        req.body.mode === "long"
          ? await summarizeLong(req.body.text)
          : await summarizeShort(req.body.text);
      return { status: 200, body: { summary: result } };
    }
    if (req.path === "/answer" && req.body.question) {
      const result =
        req.body.mode === "long"
          ? await answerViaConverse(req.body.question)
          : await answerQuestion(req.body.question);
      return { status: 200, body: { answer: result } };
    }
    return { status: 404, body: { error: "not found" } };
  } catch (err) {
    log.error("api failure", { error: String(err) });
    return { status: 500, body: { error: String(err) } };
  }
}
