// SigV4 stub. In real code you would import @aws-sdk/signature-v4 or aws4-fetch.
// For the fixture this is intentionally minimal — we just return the headers as-is so the
// fetch caller has a plausible code path.

export interface SignedRequest {
  url: string;
  method: string;
  headers: Record<string, string>;
  body?: string;
}

export interface AwsCredentials {
  accessKeyId: string;
  secretAccessKey: string;
  sessionToken?: string;
}

export function loadCredentialsFromEnv(): AwsCredentials {
  return {
    accessKeyId: process.env.AWS_ACCESS_KEY_ID ?? "",
    secretAccessKey: process.env.AWS_SECRET_ACCESS_KEY ?? "",
    sessionToken: process.env.AWS_SESSION_TOKEN,
  };
}

export async function signSigV4(
  request: SignedRequest,
  _credentials: AwsCredentials,
  _region: string,
  _service: string = "bedrock",
): Promise<SignedRequest> {
  // Stub: a real signer computes Authorization, X-Amz-Date, X-Amz-Security-Token.
  return {
    ...request,
    headers: {
      ...request.headers,
      "X-Amz-Date": new Date().toISOString().replace(/[:-]|\.\d{3}/g, ""),
      Authorization: "AWS4-HMAC-SHA256 Credential=STUB/...",
    },
  };
}
