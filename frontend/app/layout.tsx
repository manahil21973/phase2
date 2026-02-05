import type { Metadata } from "next";
import "./globals.css";
import { ToastProvider } from "@/components/providers/toast-context";
import { SessionProvider } from "@/components/providers/session-context";

// Update metadata for our Todo App
export const metadata: Metadata = {
  title: "Todo App",
  description: "A simple todo application with authentication",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="antialiased">
        <SessionProvider>
          <ToastProvider>
            {children}
          </ToastProvider>
        </SessionProvider>
      </body>
    </html>
  );
}
