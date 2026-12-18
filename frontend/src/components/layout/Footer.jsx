import { Link, useLocation } from 'react-router-dom'

function Footer() {
  const { pathname } = useLocation()
  const isCompact = pathname === '/' || pathname === '/ranji' || pathname === '/harato' || pathname === '/musyawarah' || pathname === '/kamus' || pathname === '/arsip'

  if (isCompact) {
    return (
      <footer className="site-footer home-site-footer">
        <div className="home-container home-footer-inner">
          <Link className="font-display" to="/">Pusako.AI</Link>
          <p>Informasi umum, adat salingka nagari. Konsultasikan ke ninik mamak/KAN setempat.</p>
        </div>
      </footer>
    )
  }

  return (
    <footer className="site-footer">
      <div className="site-footer-inner">
        <div>
          <Link className="font-display text-lg font-semibold tracking-[-0.04em] text-ink" to="/">
            Pusako<span className="text-maroon">.AI</span>
          </Link>
          <p className="mt-2 max-w-xl text-xs leading-5 text-stone-500">
            Informasi umum; adat salingka nagari. Konsultasikan penerapannya dengan ninik mamak atau KAN setempat.
          </p>
        </div>
        <p className="text-xs text-stone-500">Merawat cerita, menjaga warisan.</p>
      </div>
    </footer>
  )
}

export default Footer
