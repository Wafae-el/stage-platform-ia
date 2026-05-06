import React, { useState } from 'react';

const AIAssistant = () => {
  
  const [inputText, setInputText] = useState(""); // Zone de saisie
  const [aiResult, setAiResult] = useState(null); // Résultat (Succès)
  const [isLoading, setIsLoading] = useState(false); // Spinner (Chargement)
  const [errorMessage, setErrorMessage] = useState(null); // Message (Erreur)

  const handleAnalyze = async () => {
    
    if (!inputText.trim() || inputText.length < 10) {
      setErrorMessage("Le sujet est trop court pour être analysé (min 10 caractères).");
      return;
    }

    setIsLoading(true);
    setErrorMessage(null);
    setAiResult(null);

    try {
      //  Appel à ton API FastAPI (POST /predict)
      const response = await fetch("http://localhost:8000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: inputText }),
      });

      // Gestion des erreurs API (4xx, 5xx)
      if (!response.ok) {
        throw new Error(`Erreur serveur : ${response.status}`);
      }

      const data = await response.json();
      
      // 3. État Succès
      setAiResult(data);
    } catch (error) {
      // 3. État Erreur
      setErrorMessage("Le service IA est injoignable. Vérifiez que l'API Python est lancée.");
    } finally {
      // 3. État Fin de Chargement
      setIsLoading(false);
    }
  };

  return (
    <div style={styles.container}>
      <h3 style={styles.title}>✨ Assistant IA - Vérification du Sujet</h3>
      
      <textarea
        style={styles.textarea}
        placeholder="Décrivez votre sujet de stage ici pour tester sa validité..."
        value={inputText}
        onChange={(e) => setInputText(e.target.value)}
      />

      <button 
        style={isLoading ? styles.buttonDisabled : styles.button} 
        onClick={handleAnalyze} 
        disabled={isLoading}
      >
        {isLoading ? "🔍 Analyse intelligente..." : "Vérifier avec l'IA"}
      </button>

      {/* Rendu des 3 états UI */}
      {isLoading && <div style={styles.loader}>⏳ Calcul du score de conformité...</div>}
      
      {errorMessage && <div style={styles.errorCard}>⚠️ {errorMessage}</div>}

      {aiResult && (
        <div style={aiResult.prediction === "VALIDE" ? styles.successCard : styles.warningCard}>
          <h4>Résultat de l'IA : {aiResult.prediction}</h4>
          <p>Indice de fiabilité : {(aiResult.confidence * 100).toFixed(0)}%</p>
          <small>Analyse terminée en {aiResult.processing_time_ms}ms</small>
        </div>
      )}
    </div>
  );
};


const styles = {
  container: { backgroundColor: '#1e1e1e', padding: '20px', borderRadius: '12px', border: '1px solid #333', marginTop: '20px' },
  title: { color: '#4f8ef7', marginBottom: '10px' },
  textarea: { width: '100%', padding: '12px', backgroundColor: '#2d2d2d', color: 'white', border: '1px solid #444', borderRadius: '8px' },
  button: { marginTop: '10px', padding: '12px', backgroundColor: '#4f8ef7', color: 'white', border: 'none', borderRadius: '6px', cursor: 'pointer', fontWeight: 'bold' },
  buttonDisabled: { marginTop: '10px', padding: '12px', backgroundColor: '#555', color: '#888', borderRadius: '6px', cursor: 'not-allowed' },
  loader: { marginTop: '15px', color: '#4f8ef7', fontWeight: 'bold' },
  errorCard: { marginTop: '15px', padding: '12px', border: '1px solid #ff4d4d', color: '#ff4d4d', borderRadius: '6px', backgroundColor: '#2a1a1a' },
  successCard: { marginTop: '15px', padding: '12px', border: '1px solid #1d9e75', color: '#1d9e75', borderRadius: '6px', backgroundColor: '#0d2b1f' },
  warningCard: { marginTop: '15px', padding: '12px', border: '1px solid #e8a838', color: '#e8a838', borderRadius: '6px', backgroundColor: '#2b210d' }
};

export default AIAssistant;