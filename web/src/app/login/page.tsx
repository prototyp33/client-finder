"use client";

import { useActionState } from "react";
import { loginAction, type LoginState } from "./actions";

export default function LoginPage() {
  const [state, formAction, pending] = useActionState<LoginState, FormData>(
    loginAction,
    null
  );

  return (
    <main className="min-h-screen bg-[#F0EFE3] text-[#232323] flex items-center justify-center p-6">
      <div className="w-full max-w-sm bg-white border border-[#232323]/20 p-8">
        <div className="mb-6 border-b border-[#232323]/15 pb-4">
          <p className="text-xs uppercase tracking-widest text-[#232323]/60 font-mono">
            Solfico · 5 Sentits
          </p>
          <h1 className="text-xl font-semibold mt-1">
            Inteligencia Comercial
          </h1>
        </div>

        <form action={formAction} className="space-y-4">
          <div>
            <label
              htmlFor="email"
              className="block text-xs uppercase tracking-wider mb-1.5"
            >
              Correo corporativo
            </label>
            <input
              id="email"
              name="email"
              type="email"
              required
              autoComplete="email"
              className="w-full border border-[#232323]/25 bg-white px-3 py-2 text-sm focus:outline-none focus:border-[#0B4FFF]"
              placeholder="nombre@solfico.es"
            />
          </div>

          <div>
            <label
              htmlFor="password"
              className="block text-xs uppercase tracking-wider mb-1.5"
            >
              Contraseña
            </label>
            <input
              id="password"
              name="password"
              type="password"
              required
              autoComplete="current-password"
              className="w-full border border-[#232323]/25 bg-white px-3 py-2 text-sm focus:outline-none focus:border-[#0B4FFF]"
            />
          </div>

          {state?.error && (
            <p className="text-xs text-red-700 border border-red-300 bg-red-50 px-3 py-2">
              {state.error}
            </p>
          )}

          <button
            type="submit"
            disabled={pending}
            className="w-full bg-[#232323] text-white text-xs uppercase tracking-wider py-2.5 font-medium hover:bg-[#0B4FFF] transition-colors disabled:opacity-50"
          >
            {pending ? "Verificando..." : "Acceder al panel"}
          </button>
        </form>
      </div>
    </main>
  );
}
