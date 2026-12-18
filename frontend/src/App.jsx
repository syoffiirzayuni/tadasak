import { Route, Routes } from 'react-router-dom'
import ArsipPage from './pages/ArsipPage'
import Footer from './components/layout/Footer'
import Navbar from './components/layout/Navbar'
import HomePage from './pages/HomePage'
import HaratoPage from './pages/HaratoPage'
import KamusPage from './pages/KamusPage'
import MusyawarahPage from './pages/MusyawarahPage'
import RanjiPage from './pages/RanjiPage'

function NotFound() {
  return (
    <main className="page-container flex min-h-[55vh] items-center py-16">
      <div>
        <p className="eyebrow">Pusako.AI</p>
        <h1 className="mt-4 font-display text-4xl font-semibold text-ink">Halaman tidak ditemukan.</h1>
        <p className="mt-3 max-w-xl text-sm leading-6 text-stone-600">
          Tautan yang Anda buka tidak tersedia. Silakan kembali ke Beranda.
        </p>
        <a className="button button-primary mt-6" href="/">Kembali ke Beranda</a>
      </div>
    </main>
  )
}

function App() {
  return (
    <div className="min-h-screen">
      <Navbar />
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/ranji" element={<RanjiPage />} />
        <Route path="/harato" element={<HaratoPage />} />
        <Route path="/musyawarah" element={<MusyawarahPage />} />
        <Route path="/kamus" element={<KamusPage />} />
        <Route path="/arsip" element={<ArsipPage />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
      <Footer />
    </div>
  )
}

export default App
