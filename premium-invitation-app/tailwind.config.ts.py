/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: {
    extend: {
      colors: {
        cream: "#f6efe3",
        champagne: "#f3e9d2",
        ink: "#2d1f1a"
      },
      boxShadow: {
        velvet: "0 10px 30px rgba(0,0,0,0.2)"
      },
      backdropBlur: {
        xs: "2px"
      }
    }
  },
  plugins: []
};