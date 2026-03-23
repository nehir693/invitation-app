export default function HomePage() {
  return (
    <main className="flex min-h-screen items-center justify-center bg-gradient-to-b from-[#f9f3ea] to-[#e9ded2] p-6">
      <section className="glass-card w-full max-w-xl p-8 text-center">
        <p className="text-xs uppercase tracking-[0.3em] text-ink/60">Premium Invitation Builder</p>
        <h1 className="mt-3 text-3xl font-semibold text-ink">Homepage is working</h1>
        <p className="mt-3 text-sm text-ink/80">
          This route is served from <code>src/app/page.tsx</code> using the Next.js App Router.
        </p>
        <p className="mt-2 text-sm text-ink/80">
          If you can see this on Vercel, routing for <code>/</code> is fixed.
        </p>
      </section>
    </main>
  );
}