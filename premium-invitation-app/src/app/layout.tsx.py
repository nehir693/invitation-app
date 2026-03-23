import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Premium AI Invitation Builder",
  description: "Modern wedding-style invitation builder",
  metadataBase: new URL("https://example.com")
};

export default function RootLayout({
  children
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}