import '../styles/globals.css';

export const metadata = {
  title: 'TokenSight AI — Token Analytics Platform',
  description: 'Track token burn, visualize costs, and find the most efficient AI models for every task.',
};

export default function RootLayout({ children }) {
  return (
    <html lang="en" className="dark">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
      </head>
      <body style={{ background: '#05070f', color: '#f1f5f9', minHeight: '100vh' }}>
        {children}
      </body>
    </html>
  );
}
