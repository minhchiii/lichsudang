/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        crimson: {
          50: '#fdf3f3',
          100: '#fbe4e4',
          200: '#f8cece',
          300: '#f2abab',
          400: '#e87979',
          500: '#d94e4e',
          600: '#c43131',
          700: '#a42525',
          800: '#882222',
          900: '#712222',
          950: '#3d0d0d',
        },
        paper: {
          50: '#fcfaf5',
          100: '#f7f3e8',
          200: '#efe7d2',
          300: '#e3d5b2',
        },
        gold: {
          400: '#f5b82e',
          500: '#d99b16',
          600: '#b57b0d',
        },
      },
      fontFamily: {
        sans: ['"Be Vietnam Pro"', '"Inter"', 'system-ui', '-apple-system', 'sans-serif'],
        serif: ['"Newsreader"', '"Merriweather"', 'Georgia', 'serif'],
      },
    },
  },
  plugins: [],
};
