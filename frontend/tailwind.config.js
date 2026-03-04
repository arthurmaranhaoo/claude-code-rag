/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        brand: {
          50: '#f0f4ff',
          100: '#dde7ff',
          200: '#c3d2ff',
          300: '#9db3ff',
          400: '#7488ff',
          500: '#4f5eff',
          600: '#3a3ef5',
          700: '#2e2ed8',
          800: '#2729ae',
          900: '#252889',
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
