import { InstagramClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new InstagramClient({ apiKey });

  const profile = await client.profile({ username: "instagram" });
  console.log("profile", profile);
  const post = await client.post({ id: "0", post_id: "C0ffee12345" });
  console.log("post", post);
