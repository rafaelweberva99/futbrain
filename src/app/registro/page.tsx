import { redirect } from "next/navigation";
import { currentUser } from "@/lib/auth.ts";
import { getDb } from "@/lib/db/client.ts";
import { listClubs } from "@/lib/repo/teams.ts";
import { RegisterForm } from "./RegisterForm.tsx";
import { site } from "@/lib/site.ts";

export const metadata = { title: "Crear carnet · GaleríaStats" };

export default async function RegisterPage() {
  if (await currentUser()) redirect("/carnet");
  const clubs = listClubs(getDb()).map((c) => ({ id: c.id, name: c.name }));
  const { copy } = site();
  return (
    <div className="card" style={{ maxWidth: 480, margin: "24px auto" }}>
      <h1>{copy.registerHeading}</h1>
      <p className="muted">{copy.registerLead}</p>
      <RegisterForm clubs={clubs} copy={{ placeholder: copy.chooseClubPlaceholder, haveAccount: copy.haveAccount, goLogin: copy.goLogin }} />
    </div>
  );
}
