import { resolve, sep } from "node:path";

import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";
import tailwindcss from "@tailwindcss/vite";

const backendTarget = "http://backend:8000";

function backendReload() {
  return {
    name: "backend-reload",
    apply: "serve",

    configureServer(server) {
      const watchDirectory = process.env.BACKEND_WATCH_DIR;

      if (!watchDirectory) {
        return;
      }

      const backendPath = resolve(watchDirectory);

      let timer = null;
      let generation = 0;

      async function reloadWhenReady(currentGeneration, attempt = 0) {
        if (currentGeneration !== generation) {
          return;
        }

        try {
          const response = await fetch(`${backendTarget}/api/health/`, {
            cache: "no-store",
            signal: AbortSignal.timeout(1500),
          });

          if (response.ok) {
            if (currentGeneration === generation) {
              server.ws.send({
                type: "full-reload",
                path: "*",
              });
            }

            return;
          }
        } catch {}

        if (currentGeneration === generation && attempt < 15) {
          timer = setTimeout(() => {
            reloadWhenReady(currentGeneration, attempt + 1);
          }, 800);
        }
      }

      function handleFileChange(event, filename) {
        const filePath = resolve(filename);

        if (
          !["add", "change", "unlink"].includes(event) ||
          !filePath.startsWith(`${backendPath}${sep}`) ||
          !filePath.endsWith(".py")
        ) {
          return;
        }

        generation += 1;

        clearTimeout(timer);

        const currentGeneration = generation;

        timer = setTimeout(() => {
          reloadWhenReady(currentGeneration);
        }, 1800);
      }

      server.watcher.add(backendPath);
      server.watcher.on("all", handleFileChange);

      server.httpServer?.once("close", () => {
        generation += 1;

        clearTimeout(timer);

        server.watcher.off("all", handleFileChange);
      });
    },
  };
}

export default defineConfig({
  plugins: [vue(), tailwindcss(), backendReload()],

  server: {
    host: "0.0.0.0",
    port: 8080,
    strictPort: true,

    watch: {
      usePolling: true,
      interval: 300,
    },

    proxy: {
      "/api": {
        target: backendTarget,
        changeOrigin: true,
        secure: false,
      },
    },
  },

  build: {
    outDir: "dist",
    emptyOutDir: true,
  },
});
