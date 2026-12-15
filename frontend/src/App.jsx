
import { NavLink, Route, Routes } from 'react-router'
import HomePage from './pages/HomePage.jsx'
import AssistantPage from './pages/AssistantPage.jsx'
import FavoritesPage from './pages/FavoritesPage.jsx'
import './App.css'

function App() {
  return (
    <>
      <header className="header gift-header">
        <NavLink to="/" className="logo">
          🎁 GiftAI
        </NavLink>

        <nav>
          <NavLink to="/" end>Acasă</NavLink>
          <NavLink to="/asistent">Recomandări</NavLink>
          <NavLink to="/favorite">♡ Favorite</NavLink>
        </nav>
      </header>

      <main className="container">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/asistent" element={<AssistantPage />} />
          <Route path="/favorite" element={<FavoritesPage />} />
          <Route path="*" element={<p>Pagina nu există.</p>} />
        </Routes>
      </main>

      <footer className="gift-footer">
        <strong>GiftAI</strong>
        <p>Cadouri inspirate. Alegeri inteligente.</p>
        <small>
          Proiect IS + IA | Ciprian Andrei | 2026
        </small>
      </footer>
    </>
  )
}

export default App
