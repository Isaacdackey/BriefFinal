/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'custom-green': '#1E453E',
        'custom-white': '#F5F5F5',
      },
      fontFamily: {
        'crimson': ['Crimson Text', 'serif'],
        'anonymous': ['Anonymous Pro', 'monospace'],
      },
    },
  },
  plugins: [],
}