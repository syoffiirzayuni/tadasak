import { useState } from 'react'
import { ChevronDown, Menu, X } from 'lucide-react'
import { Link, NavLink, useLocation } from 'react-router-dom'
import { navigation } from '../../data/homeContent'

function Navbar() {
  const { pathname } = useLocation()
  const isHome = pathname === '/'
  const isRanji = pathname === '/ranji'
  const isHarato = pathname === '/harato'
  const isMusyawarah = pathname === '/musyawarah'
  const isKamus = pathname === '/kamus'
  const isArsip = pathname === '/arsip'
  const isCompact = isHome || isRanji || isHarato || isMusyawarah || isKamus || isArsip
  const [language, setLanguage] = useState('ID')
  const [menuOpen, setMenuOpen] = useState(false)

  return (
    <header className={`site-header${isCompact ? ' home-site-header' : ''}${isKamus ? ' kamus-site-header' : ''}`}>
      <div className={`site-header-inner${isCompact ? ' home-site-header-inner' : ''}`}>
        <Link aria-label="Pusako.AI, Beranda" className={`brand-lockup${isCompact ? ' home-brand-lockup' : ''}`} to="/">
          <span className={`brand-mark${isCompact ? ' home-brand-mark' : ''}`} aria-hidden="true">
            {isCompact ? (
              <svg fill="none" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path d="M4 10 12 4l8 6M6 10v7m4-7v7m4-7v7m4-7v7M4 18h16M8 21h8" stroke="currentColor" strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.6" />
              </svg>
            ) : 'P'}
          </span>
          <span className="leading-tight">
            <span className="block font-display text-[18px] font-semibold tracking-[-0.04em] text-ink">
              Pusako<span className="text-maroon">.AI</span>
            </span>
            {!isCompact && (
              <span className="hidden text-[8px] font-medium uppercase tracking-[0.13em] text-stone-500 sm:block">
                Merawat cerita, menjaga warisan
              </span>
            )}
          </span>
        </Link>

        <nav aria-label="Navigasi utama" className={isCompact ? 'home-header-nav' : 'hidden items-center gap-5 xl:flex'}>
          {navigation.map((item) => (
            <NavLink
              className={({ isActive }) => `nav-link${isActive ? ' nav-link-active' : ''}`}
              end={item.to === '/'}
              key={item.to}
              to={item.to}
            >
              {item.label}
            </NavLink>
          ))}
        </nav>

        <div className={`flex items-center gap-4${isCompact ? ' home-header-actions' : ''}`}>
          <button
            aria-label={`Bahasa: ${language === 'ID' ? 'Indonesia' : 'Minang'}. Klik untuk mengganti`}
            className={`language-switch${isCompact ? ' home-language-switch' : ''}`}
            onClick={() => setLanguage((current) => (current === 'ID' ? 'MI' : 'ID'))}
            type="button"
          >
            {isCompact ? (
              <>
                {language === 'ID' ? 'Bahasa Indonesia' : 'Bahaso Minang'}
                <ChevronDown aria-hidden="true" size={9} />
              </>
            ) : (
              <>
                <span className={language === 'ID' ? 'language-active' : ''}>ID</span>
                <span className="language-divider">/</span>
                <span className={language === 'MI' ? 'language-active' : ''}>MI</span>
              </>
            )}
          </button>
          {!isCompact && (
            <Link className="button button-small button-outline hidden sm:inline-flex" to="/ranji">
              Mulai Susun Ranji
            </Link>
          )}
          {isCompact && (
            <button
              aria-expanded={menuOpen}
              aria-label={menuOpen ? 'Tutup menu' : 'Buka menu'}
              className="home-menu-toggle"
              onClick={() => setMenuOpen((open) => !open)}
              type="button"
            >
              {menuOpen ? <X size={17} /> : <Menu size={17} />}
            </button>
          )}
        </div>
      </div>
      {isCompact ? (
        menuOpen && (
          <nav aria-label={`Navigasi ${isHome ? 'Beranda' : isRanji ? 'Ranji' : isHarato ? 'Harato Saya' : isMusyawarah ? 'Ruang Musyawarah' : isKamus ? 'Kamus Adat' : 'Arsip Kaum'} seluler`} className="home-mobile-menu">
            {navigation.map((item) => (
              <NavLink
                className={({ isActive }) => `home-mobile-link${isActive ? ' home-mobile-link-active' : ''}`}
                end={item.to === '/'}
                key={item.to}
                onClick={() => setMenuOpen(false)}
                to={item.to}
              >
                {item.label}
              </NavLink>
            ))}
          </nav>
        )
      ) : (
        <nav aria-label="Navigasi seluler" className="mobile-nav xl:hidden">
          {navigation.map((item) => (
            <NavLink
              className={({ isActive }) => `mobile-nav-link${isActive ? ' mobile-nav-active' : ''}`}
              end={item.to === '/'}
              key={item.to}
              to={item.to}
            >
              {item.label}
            </NavLink>
          ))}
        </nav>
      )}
    </header>
  )
}

export default Navbar
