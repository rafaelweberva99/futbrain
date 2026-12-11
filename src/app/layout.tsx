import type { Metadata } from "next";
import { Anton, Inter } from "next/font/google";
import Link from "next/link";
import { logout } from "./actions.ts";
import { currentUser } from "@/lib/auth.ts";
import { site } from "@/lib/site.ts";
import "./globals.css";
import "./theme-ar.css";

// Tipografías del tema argentino. Sin preload: la versión chilena no las pide ni las descarga.
const display = Anton({
  weight: "400",
  subsets: ["latin"],
  variable: "--font-display",
  preload: false,
  display: "swap",
});
const body = Inter({
  subsets: ["latin"],
  variable: "--font-body",
  preload: false,
  display: "swap",
});

export function generateMetadata(): Metadata {
  return {
    title: { default: `${site().brand} · ${site().copy.question}`, template: `%s · ${site().brand}` },
    description: site().description,
  };
}

export const dynamic = "force-dynamic";

export default async function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const user = await currentUser();
  const cfg = site();
  return (
    <html
      lang={cfg.locale}
      data-site={cfg.country}
      className={
        cfg.country === "ar"
          ? `${display.variable} ${body.variable}`
          : undefined
      }
    >
      <body>
        <header className="site-header">
          <div className="container">
            <Link href="/" className="brand">
              <span className="brand-mark" aria-hidden>
                {cfg.brandMark}
              </span>
              {cfg.brand}
            </Link>
            <nav className="nav" aria-label="Principal">
              {user && <Link href="/partidos">Marcar partidos</Link>}
              {user && <Link href="/carnet">Mi carnet</Link>}
              <Link href="/rankings">Rankings</Link>
              <Link href="/clubes">Clubes</Link>
              {user ? (
                <>
                  <Link href="/perfil">@{user.username}</Link>
                  <form action={logout}>
                    <button type="submit">Salir</button>
                  </form>
                </>
              ) : (
                <>
                  <Link href="/ingresar">Ingresar</Link>
                  <Link href="/registro" className="btn">
                    Crear carnet
                  </Link>
                </>
              )}
            </nav>
          </div>
        </header>
        <main className="container">{children}</main>
        <footer className="site-footer">
          <div className="container">
            {cfg.license ? (
              <>
                Datos de partidos:{" "}
                {cfg.sources.map((s, i) => (
                  <span key={s.url}>
                    {i > 0 && (i === cfg.sources.length - 1 ? " y " : ", ")}
                    <a href={s.url} rel="noreferrer">
                      {s.name}
                    </a>
                  </span>
                ))}
                , bajo licencia{" "}
                <a href={cfg.license.url} rel="license noreferrer">
                  {cfg.license.name}
                </a>
                . Autores y detalle en <Link href="/datos">Fuentes</Link>.{" "}
                {cfg.brand} no está afiliado a la {cfg.federation} ni a ningún
                club.
              </>
            ) : (
              <>
                Resultados históricos:{" "}
                <Link href="/datos">
                  worldfootball.net vía yorobot/cache.wfb.txt
                </Link>
                , con chequeos de calidad propios. {cfg.brand} no está afiliado
                a la {cfg.federation} ni a ningún club.
              </>
            )}
          </div>
        </footer>
      </body>
    </html>
  );
}
