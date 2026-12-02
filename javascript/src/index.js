import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class InstagramClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-instagram-js/0.3.0" });
    this["comments"] = (...args) => this.request("instagram-comments", ...args);
    this["post"] = (...args) => this.request("instagram-post", ...args);
    this["profile"] = (...args) => this.request("instagram-profile", ...args);
    this["reels"] = (...args) => this.request("instagram-reels", ...args);
    this["userPosts"] = (...args) => this.request("instagram-user-posts", ...args);
  }
}

export { InstagramClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.3.0";
export default InstagramClient;
