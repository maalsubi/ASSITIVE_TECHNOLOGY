import { config } from "dotenv";
import { resolve } from "node:path";
import mongoose from "mongoose";
import { app } from "./app.js";
config({ path: resolve(process.cwd(), "../.env"), quiet: true });
if (process.env.MONGODB_URI) {
  mongoose
    .connect(process.env.MONGODB_URI, { serverSelectionTimeoutMS: 5000 })
    .catch(() =>
      console.error(
        "MongoDB unavailable. Contact requests will return a retry message until connected.",
      ),
    );
}
if (process.env.TRUST_PROXY_HOPS === "1") app.set("trust proxy", 1);
const host = process.env.HOST || "127.0.0.1";
const server = app.listen(Number(process.env.PORT || 3001), host, () =>
  console.log(`TSI server listening on ${host}:${process.env.PORT || 3001}`),
);
for (const signal of ["SIGINT", "SIGTERM"])
  process.on(signal, () =>
    server.close(() => {
      void mongoose.disconnect().then(() => process.exit(0));
    }),
  );
