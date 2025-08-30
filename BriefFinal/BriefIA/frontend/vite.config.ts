// frontend/vite.config.ts
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    host: "127.0.0.1",          // << important: on fige 127.0.0.1
    port: 5173,
    proxy: {
      "/api": {
        target: "http://127.0.0.1:8000",
        changeOrigin: true,
        // si ton backend utilise des websockets plus tard :
        ws: true,
        // si tu avais un préfixe à réécrire (ici non nécessaire) :
        // rewrite: (path) => path.replace(/^\/api/, "/api"),
      },
    },
  },
});
