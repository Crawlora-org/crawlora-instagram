import { InstagramClient } from "../src/index.js";

const client = new InstagramClient({ apiKey: "test-key" });
void client.comments({"url": "sample"});
void client.request("instagram-comments", {"url": "sample"});
const streamResponse: Promise<Response> = client.request("instagram-comments", {"url": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("instagram-comments", {"url": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.comments({"url": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("instagram-comments", {"url": "sample", "max_id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("instagram-comments", {"url": "sample"}, { responseType: "text" });
void rawText;



// @ts-expect-error The selected operation requires its documented params.
void client.comments();
