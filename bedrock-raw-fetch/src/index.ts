import { handleApi } from "./routes/api";
import { log } from "./utils/log";

async function main(): Promise<void> {
  const summary = await handleApi({
    path: "/summarize",
    body: { text: "AWS Bedrock provides foundation models from multiple providers.", mode: "short" },
  });
  log.info("summary result", { summary });

  const answer = await handleApi({
    path: "/answer",
    body: { question: "What is the capital of France?" },
  });
  log.info("answer result", { answer });
}

if (require.main === module) {
  main().catch((err) => {
    log.error("fatal", { error: String(err) });
    process.exit(1);
  });
}

export { main };
