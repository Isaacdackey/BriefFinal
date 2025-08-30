import React from "react";
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';
import { BriefForm } from "../components/BriefForm";
import { MarkdownViewer } from "../components/MarkdownViewer";
import { generateBrief } from "../api/client";
import type { BriefFormIn, BriefOut, BriefType } from "../types/api";
import { useSearchParams } from "react-router-dom";

export default function Generate() {
  const [searchParams] = useSearchParams();
  const initialType = (searchParams.get("type") as BriefType) || "creatif";
  
  const [loading, setLoading] = React.useState(false);
  const [error, setError] = React.useState<string | null>(null);
  const [result, setResult] = React.useState<BriefOut | null>(null);

  const handleSubmit = async (values: BriefFormIn) => {
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const data = await generateBrief(values);
      setResult(data);
    } catch (e: any) {
      setError(e?.message ?? "Une erreur est survenue.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex min-h-screen flex-col bg-custom-green font-crimson">
      <Navbar />
      
      <div className="mt-5 flex flex-1 flex-col p-4 lg:flex-row lg:p-6">
        {/* Formulaire */}
        <div className="w-full lg:w-1/2 lg:pr-4">
          <div className="rounded-lg bg-gradient-to-br from-emerald-800/50 to-emerald-900/50 p-4 shadow-lg md:p-6">
            <h2 className="mb-4 text-xl font-bold text-custom-white md:mb-6 md:text-2xl">Créer votre Brief</h2>
            
            <BriefForm onSubmit={handleSubmit} loading={loading} initialType={initialType} />
            
            {error && (
              <div className="mt-4 text-sm text-red-300 bg-red-900/50 border border-red-700 p-3 rounded">
                {error}
              </div>
            )}
          </div>
        </div>

        {/* Résultat */}
        <div className="mt-6 w-full lg:mt-0 lg:w-1/2 lg:pl-4">
          <div className="h-full rounded-lg bg-gradient-to-br from-gray-800 to-gray-900 p-4 shadow-lg md:p-6">
            <h2 className="mb-4 text-xl font-bold text-custom-white md:mb-6 md:text-2xl">Résultat du Brief</h2>
            
            {!result && !loading && (
              <div className="flex h-64 items-center justify-center md:h-[calc(100%-80px)]">
                <div className="text-center text-gray-400">
                  <svg className="mx-auto mb-2 h-10 w-10 md:mb-4 md:h-16 md:w-16" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                  </svg>
                  <p className="text-sm md:text-base">Le brief généré s'affichera ici</p>
                  <p className="mt-1 text-xs md:mt-2 md:text-sm">Remplissez le formulaire et cliquez sur Générer</p>
                </div>
              </div>
            )}
            
            {loading && (
              <div className="flex h-64 items-center justify-center md:h-[calc(100%-80px)]">
                <div className="text-center text-gray-400">
                  <div className="mx-auto mb-4 h-8 w-8 animate-spin rounded-full border-2 border-gray-300 border-t-emerald-500"></div>
                  <p className="text-sm md:text-base">Génération en cours...</p>
                </div>
              </div>
            )}
            
            {result && (
              <div className="h-64 overflow-y-auto rounded-lg bg-gray-950 p-4 md:h-[calc(100%-80px)] md:p-6 shadow-inner">
                <MarkdownViewer markdown={result.contenuMarkdown} />
              </div>

            )}
          </div>
        </div>
      </div>
      
      <Footer />
    </div>
  );
}