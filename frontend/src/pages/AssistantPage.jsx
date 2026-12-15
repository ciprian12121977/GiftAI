
import { useEffect, useState } from 'react'
import {
  recommendGifts,
  getFavorites,
  addFavorite,
  deleteFavorite,
} from '../api.js'

const INITIAL_FORM = {
  recipient: '',
  age: '',
  occasion: '',
  budget: '',
  interests: '',
}

function AssistantPage() {
  const [form, setForm] = useState(INITIAL_FORM)
  const [recommendations, setRecommendations] = useState([])
  const [model, setModel] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [favoriteIds, setFavoriteIds] = useState([])
  const [saving, setSaving] = useState(null)
  const [favoriteError, setFavoriteError] = useState('')

  useEffect(() => {
    getFavorites()
      .then(data => setFavoriteIds(data.map(gift => gift.id)))
      .catch(err => setFavoriteError(err.message))
  }, [])

  async function handleFavorite(giftId) {
    setSaving(giftId)
    setFavoriteError('')

    try {
      if (favoriteIds.includes(giftId)) {
        await deleteFavorite(giftId)

        setFavoriteIds(previous =>
          previous.filter(id => id !== giftId)
        )
      } else {
        await addFavorite(giftId)

        setFavoriteIds(previous => [...previous, giftId])
      }
    } catch (err) {
      setFavoriteError(err.message)

      try {
        const data = await getFavorites()
        setFavoriteIds(data.map(gift => gift.id))
      } catch {
        // Pastram mesajul de eroare.
      }
    } finally {
      setSaving(null)
    }
  }

  function handleChange(event) {
    const { name, value } = event.target

    setForm(previous => ({
      ...previous,
      [name]: value,
    }))
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setLoading(true)
    setError('')
    setFavoriteError('')
    setRecommendations([])

    try {
      const data = await recommendGifts({
        ...form,
        recipient: form.recipient.trim(),
        occasion: form.occasion.trim(),
        interests: form.interests.trim(),
        age: Number(form.age),
        budget: Number(form.budget),
      })

      setRecommendations(data.recommendations)
      setModel(data.model)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  function handleReset() {
    setForm(INITIAL_FORM)
    setRecommendations([])
    setError('')
    setFavoriteError('')
    setModel('')
  }

  return (
    <>
      <div className="gift-heading">
        <span className="gift-eyebrow">
          ASISTENT INTELIGENT
        </span>

        <h1>🎁 Găsește cadoul potrivit</h1>

        <p className="subtitle">
          Descoperă idei de cadouri personalizate
          în funcție de interese și buget.
        </p>
      </div>

      <section className="card">
        <h2>Despre destinatar</h2>

        <form className="gift-form" onSubmit={handleSubmit}>
          <label>
            Pentru cine este cadoul?
            <input
              name="recipient"
              value={form.recipient}
              onChange={handleChange}
              placeholder="Ex: Prietenă, mamă, coleg"
              maxLength={100}
              required
            />
          </label>

          <div className="gift-form-row">
            <label>
              Vârsta
              <input
                type="number"
                name="age"
                value={form.age}
                onChange={handleChange}
                min="0"
                max="120"
                placeholder="25"
                required
              />
            </label>

            <label>
              Buget maxim per cadou (lei)
              <input
                type="number"
                name="budget"
                value={form.budget}
                onChange={handleChange}
                min="0.01"
                max="100000"
                step="0.01"
                placeholder="200"
                required
              />
            </label>
          </div>

          <label>
            Ocazia
            <input
              name="occasion"
              value={form.occasion}
              onChange={handleChange}
              placeholder="Ex: Zi de naștere, Crăciun"
              maxLength={100}
              required
            />
          </label>

          <label>
            Pasiuni și interese
            <textarea
              name="interests"
              value={form.interests}
              onChange={handleChange}
              placeholder="Ex: Lectură, cafea, călătorii"
              rows={3}
              maxLength={500}
              required
            />
          </label>

          <div className="gift-actions">
            <button type="submit" disabled={loading}>
              {loading
                ? 'Se generează recomandările...'
                : '✨ Generează recomandări'}
            </button>

            <button
              type="button"
              className="button-secondary"
              onClick={handleReset}
              disabled={loading}
            >
              Resetează
            </button>
          </div>
        </form>

        {loading && (
          <p className="muted" role="status">
            Inteligența artificială analizează preferințele.
            Te rugăm să aștepți.
          </p>
        )}

        {error && (
          <div className="status status-error" role="alert">
            {error}
          </div>
        )}
      </section>

      {favoriteError && (
        <div className="status status-error" role="alert">
          {favoriteError}
        </div>
      )}

      {recommendations.length > 0 && (
        <section>
          <h2>Recomandările tale</h2>

          <div className="gift-results">
            {recommendations.map((gift, index) => (
              <article className="gift-card" key={gift.id}>
                <span className="gift-number">
                  Ideea {index + 1}
                </span>

                <h3>{gift.name}</h3>

                <p>{gift.description}</p>

                <div className="gift-price">
                  {Number(gift.price).toFixed(2)} lei
                </div>

                <button
                  type="button"
                  className={
                    favoriteIds.includes(gift.id)
                      ? 'favorite-button favorite-active'
                      : 'favorite-button'
                  }
                  disabled={saving !== null}
                  aria-pressed={favoriteIds.includes(gift.id)}
                  onClick={() => handleFavorite(gift.id)}
                >
                  {saving === gift.id
                    ? 'Se actualizează...'
                    : favoriteIds.includes(gift.id)
                      ? '♥ Salvat la favorite'
                      : '♡ Adaugă la favorite'}
                </button>
              </article>
            ))}
          </div>

          <p className="muted">
            Recomandări generate de {model}.
            Prețurile sunt estimative.
          </p>
        </section>
      )}
    </>
  )
}

export default AssistantPage
