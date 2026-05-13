export const REGION = "us-east-1";

export const MODEL_HAIKU = "anthropic.claude-3-haiku-20240307-v1:0";
export const MODEL_SONNET = "anthropic.claude-3-sonnet-20240229-v1:0";

export const DEFAULT_MAX_TOKENS = 1024;
export const ANTHROPIC_BEDROCK_VERSION = "bedrock-2023-05-31";

export function bedrockRuntimeHost(region: string = REGION): string {
  return `bedrock-runtime.${region}.amazonaws.com`;
}

export function bedrockInvokeUrl(modelId: string, region: string = REGION): string {
  return `https://${bedrockRuntimeHost(region)}/model/${encodeURIComponent(modelId)}/invoke`;
}

export function bedrockConverseUrl(modelId: string, region: string = REGION): string {
  return `https://${bedrockRuntimeHost(region)}/model/${encodeURIComponent(modelId)}/converse`;
}
