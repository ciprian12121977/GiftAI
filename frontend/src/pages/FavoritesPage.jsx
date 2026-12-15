
import { useEffect, useState } from 'react'
import { Link } from 'react-router'
import { getFavorites, deleteFavorite } from '../api'

export default function FavoritesPage() {
  const [favorites, setFavorites] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [deleting, setDeleting] = useState(null)

  useEffect(() => {
    getFavorites()
      .then(setFavorites)
      .catch(err => setError(err.message))
      .finally(() => setLoading(false))
  }, [])

  async function handleDelete(giftId) {
    setError('')
    setDeleting(giftId)

    try {
      await deleteFavorite(giftId)

      setFavorites(previous =>
        previous.filter(gift => gift.id !== giftId)
      )
    } catch (err) {
      setError(err.message)
    } finally {
      setDeleting(null)
    }
  }

  return (
    <div>
      <div className="gift-heading">
        <h1>❤️ Cadourile mele favorite</h1>
        <p>
          Păstrează ideile de cadouri care îți plac
          și revino la ele oricând.
        </p>
      </div>

      {loading && <p>Se încarcă favoritele...</p>}

      {error && (
        <div className="error">{error}</div>
      )}

      {!loading && !error && favorites.length === 0 && (
        <div className="gift-empty">
          <h2>Nu ai încă niciun cadou salvat</h2>
          <p>
            Generează recomandări și salvează
            cadourile care îți plac.
          </p>
          <Link to="/asistent">
            Descoperă idei de cadouri
          </Link>
        </div>
      )}

      <div className="gift-results">
        {favorites.map(gift => (
          <div className="gift-card" key={gift.id}>
            <h3>{gift.name}</h3>

            <p>{gift.description}</p>

            <div className="gift-price">
              {Number(gift.price).toFixed(2)} lei
            </div>

            <button
              className="favorite-button"
              disabled={deleting !== null}
              onClick={() => handleDelete(gift.id)}
            >
              {deleting === gift.id
                ? 'Se elimină...'
                : '♡ Elimină de la favorite'}
            </button>
          </div>
        ))}
      </div>
    </div>
  )
}
