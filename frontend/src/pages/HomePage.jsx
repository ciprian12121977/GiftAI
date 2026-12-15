
import { useEffect, useState } from 'react'
import { Link } from 'react-router'
import { api } from '../api.js'

function HomePage() {
  const [health, setHealth] = useState(null)
  const [healthError, setHealthError] = useState('')
  const [ai, setAi] = useState(null)
  const [aiError, setAiError] = useState('')

  useEffect(() => {
    api.getHealth()
      .then(setHealth)
      .catch(err => setHealthError(err.message))

    api.getAiStatus()
      .then(setAi)
      .catch(err => setAiError(err.message))
  }, [])

  const modelReady =
    ai?.ollama === 'disponibil' &&
    (
      ai.models.includes(ai.model) ||
      ai.models.includes(`${ai.model}:latest`)
    )

  return (
    <>
      <section className="gift-hero">
        <div className="gift-hero-icon">🎁</div>

        <span className="gift-eyebrow">
          CADOURI PERSONALIZATE CU INTELIGENȚĂ ARTIFICIALĂ
        </span>

        <h1>Cadoul potrivit începe cu o idee bună.</h1>

        <p>
          Descoperă cadouri inspirate pentru persoanele
          importante din viața ta. GiftAI analizează
          preferințele, ocazia și bugetul pentru a găsi
          recomandări potrivite.
        </p>

        <div className="hero-actions">
          <Link className="gift-primary-link" to="/asistent">
            ✨ Găsește un cadou
          </Link>

          <Link className="gift-secondary-link" to="/favorite">
            ♡ Favoritele mele
          </Link>
        </div>
      </section>

      <section className="gift-statistics">
        <div>
          <strong>60</strong>
          <span>Idei de cadouri</span>
        </div>

        <div>
          <strong>15</strong>
          <span>Categorii de interese</span>
        </div>

        <div>
          <strong>3</strong>
          <span>Recomandări personalizate</span>
        </div>

        <div>
          <strong>Local</strong>
          <span>Model de inteligență artificială</span>
        </div>
      </section>

      <section className="gift-how">
        <h2>Cum funcționează?</h2>

        <div className="gift-results">
          <article className="gift-card">
            <span className="feature-icon">📝</span>
            <h3>1. Completează preferințele</h3>
            <p>
              Introdu vârsta, ocazia, bugetul
              și interesele destinatarului.
            </p>
          </article>

          <article className="gift-card">
            <span className="feature-icon">✨</span>
            <h3>2. Descoperă recomandările</h3>
            <p>
              Inteligența artificială selectează
              trei cadouri din catalogul disponibil.
            </p>
          </article>

          <article className="gift-card">
            <span className="feature-icon">❤️</span>
            <h3>3. Salvează ideile preferate</h3>
            <p>
              Adaugă cadourile la favorite
              și consultă-le oricând.
            </p>
          </article>
        </div>
      </section>

      <section className="card gift-system">
        <h2>Starea sistemului</h2>

        <div className="system-grid">
          <div className="system-item">
            <strong>Backend și baza de date</strong>

            {!health && !healthError && (
              <p>Se verifică...</p>
            )}

            {health && (
              <div className="status status-ok">
                <p>Backend conectat</p>
                <p>Baza de date: {health.database}</p>
              </div>
            )}

            {healthError && (
              <div className="status status-error">
                {healthError}
              </div>
            )}
          </div>

          <div className="system-item">
            <strong>Inteligență artificială locală</strong>

            {!ai && !aiError && (
              <p>Se verifică...</p>
            )}

            {ai && (
              <div className={
                `status ${modelReady
                  ? 'status-ok'
                  : 'status-error'}`
              }>
                <p>
                  {modelReady
                    ? 'Model disponibil'
                    : 'Model indisponibil'}
                </p>
                <p>Model: {ai.model}</p>
              </div>
            )}

            {aiError && (
              <div className="status status-error">
                {aiError}
              </div>
            )}
          </div>
        </div>

        <p className="muted">
          Documentație tehnică:{' '}
          <a
            href={`${api.url}/docs`}
            target="_blank"
            rel="noreferrer"
          >
            Swagger API
          </a>
        </p>
      </section>
    </>
  )
}

export default HomePage
