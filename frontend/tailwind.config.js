/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './app/**/*.{js,ts,jsx,tsx,mdx}',
    './pages/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  darkMode: 'class',
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', '-apple-system', 'BlinkMacSystemFont', 'sans-serif'],
        mono: ['JetBrains Mono', 'Fira Code', 'monospace'],
      },
      colors: {
        surface: {
          base: '#05070f',
          1: '#0d1117',
          2: '#161b27',
          3: '#1e2535',
          4: '#252d3d',
        },
        violet: {
          DEFAULT: '#7c3aed',
          light: '#8b5cf6',
          dim: 'rgba(124,58,237,0.15)',
        },
        emerald: {
          DEFAULT: '#10b981',
          dim: 'rgba(16,185,129,0.15)',
        },
      },
      backgroundImage: {
        'mesh-violet': `
          radial-gradient(ellipse 80% 50% at 20% -20%, rgba(124,58,237,0.12) 0%, transparent 60%),
          radial-gradient(ellipse 60% 40% at 80% 110%, rgba(79,70,229,0.10) 0%, transparent 60%)
        `,
        'mesh-green': `
          radial-gradient(ellipse 60% 40% at 80% -10%, rgba(16,185,129,0.10) 0%, transparent 60%)
        `,
        'card-shine': 'linear-gradient(135deg, rgba(255,255,255,0.04) 0%, transparent 50%)',
      },
      animation: {
        'spin-slow': 'spin 3s linear infinite',
        'pulse-slow': 'pulse 3s ease-in-out infinite',
        'bounce-sm': 'bounceSm 1s ease-in-out infinite',
      },
      keyframes: {
        bounceSm: {
          '0%,100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-4px)' },
        },
      },
      boxShadow: {
        'glow-violet': '0 0 30px rgba(124,58,237,0.25), 0 0 60px rgba(124,58,237,0.10)',
        'glow-emerald': '0 0 25px rgba(16,185,129,0.20)',
        'card': '0 4px 24px rgba(0,0,0,0.4), 0 1px 3px rgba(0,0,0,0.3)',
        'card-hover': '0 8px 40px rgba(0,0,0,0.5)',
      },
    },
  },
  plugins: [require('@tailwindcss/typography')],
};
