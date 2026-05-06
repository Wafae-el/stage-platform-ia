import React, { useState, useEffect } from 'react';
import { Users, Briefcase, PlusCircle, CheckCircle, XCircle, Clock, FileText, Search, Filter } from 'lucide-react';
import AIAssistant from './AIAssistant'; // Importation de l'IA

const API_URL = 'http://localhost:5000/api';

const api = {
  getUsers: async () => {
    const response = await fetch(`${API_URL}/users`);
    return response.json();
  },
  getStages: async () => {
    const response = await fetch(`${API_URL}/stages`);
    return response.json();
  },
  getStagesByEtudiant: async (id) => {
    const response = await fetch(`${API_URL}/stages/etudiant/${id}`);
    return response.json();
  },
  createStage: async (stageData) => {
    const response = await fetch(`${API_URL}/stages`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(stageData)
    });
    return response.json();
  },
  updateStatut: async (id, statut, commentaire) => {
    const response = await fetch(`${API_URL}/stages/${id}/statut`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ statut, commentaire })
    });
    return response.json();
  },
  getStatistiques: async () => {
    const response = await fetch(`${API_URL}/statistiques`);
    return response.json();
  }
};

// --- COMPOSANTS DE VUE (DÉFINITIONS MANQUANTES) ---

const LoginView = ({ users, onLogin }) => (
  <div className="max-w-md mx-auto bg-gray-800 p-8 rounded-xl border border-gray-700">
    <h2 className="text-xl font-bold mb-6 text-center">Connexion</h2>
    <div className="space-y-4">
      {users.map(user => (
        <button
          key={user.id}
          onClick={() => onLogin(user)}
          className="w-full p-4 bg-gray-700 hover:bg-gray-600 rounded-lg text-left transition-all border border-gray-600 flex justify-between items-center"
        >
          <span>{user.nom}</span>
          <span className="text-xs px-2 py-1 bg-gray-800 rounded text-gray-400 uppercase">{user.role}</span>
        </button>
      ))}
    </div>
  </div>
);

const EtudiantView = ({ user }) => (
  <div className="space-y-6">
    <div className="bg-gray-800 p-6 rounded-xl border border-gray-700">
      <h2 className="text-xl font-bold mb-4 text-blue-400">Mon Espace Étudiant</h2>
      <p className="text-gray-400">Bienvenue, ici vous pouvez suivre vos demandes de stage.</p>
    </div>
    {/* On affiche l'assistant IA ici spécifiquement pour l'étudiant */}
    <AIAssistant />
  </div>
);

const AdminView = ({ user }) => (
  <div className="bg-gray-800 p-6 rounded-xl border border-gray-700">
    <h2 className="text-xl font-bold mb-4 text-purple-400">Tableau de Bord Admin</h2>
    <p className="text-gray-400">Validation et suivi global des stages.</p>
  </div>
);

// --- COMPOSANT PRINCIPAL ---

function App() {
  const [currentUser, setCurrentUser] = useState(null);
  const [view, setView] = useState('login');
  const [users, setUsers] = useState([]);

  useEffect(() => {
    loadUsers();
  }, []);

  const loadUsers = async () => {
    try {
      const data = await api.getUsers();
      setUsers(data);
    } catch (error) {
      console.error('Erreur:', error);
    }
  };

  const handleLogin = (user) => {
    setCurrentUser(user);
    setView(user.role === 'admin' ? 'admin' : 'etudiant');
  };

  const handleLogout = () => {
    setCurrentUser(null);
    setView('login');
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900 text-gray-100">
      <header className="bg-gray-800/50 backdrop-blur-md border-b border-gray-700 shadow-xl">
        <div className="max-w-7xl mx-auto px-6 py-4">
          <div className="flex justify-between items-center">
            <div className="flex items-center gap-3">
              <Briefcase className="text-blue-400" size={32} />
              <div>
                <h1 className="text-2xl font-bold text-white">Plateforme de Stages</h1>
                <p className="text-sm text-gray-400">Gestion & Suivi des déclarations</p>
              </div>
            </div>
            {currentUser && (
              <div className="flex items-center gap-4">
                <div className="text-right">
                  <p className="text-sm font-semibold text-white">{currentUser.nom}</p>
                  <p className="text-xs text-gray-400">{currentUser.role === 'admin' ? 'Administrateur' : 'Étudiant'}</p>
                </div>
                <button
                  onClick={handleLogout}
                  className="px-4 py-2 bg-red-600 hover:bg-red-700 rounded-lg text-white font-medium transition-all"
                >
                  Déconnexion
                </button>
              </div>
            )}
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 py-8">
        {view === 'login' && <LoginView users={users} onLogin={handleLogin} />}
        {view === 'etudiant' && <EtudiantView user={currentUser} />}
        {view === 'admin' && <AdminView user={currentUser} />}
      </main>
      
      {/* Footer / Copyright */}
      <footer className="text-center py-8 text-gray-500 text-sm">
        &copy; 2025 Plateforme de Stages - Intégration IA par Wafae El Kari
      </footer>
    </div>
  );
}

// L'EXPORT INDISPENSABLE
export default App;
