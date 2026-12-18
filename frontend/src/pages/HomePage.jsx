import { ArrowRight, Sparkles } from 'lucide-react'
import { Link } from 'react-router-dom'
import FeatureCard from '../components/ui/FeatureCard'
import { homeFeatures, inheritanceTypes } from '../data/homeContent'

function BundoIllustration() {
  return (
    <svg
      aria-label="Ilustrasi Bundo Kanduang dan rumah gadang"
      className="home-bundo-illustration"
      fill="none"
      role="img"
      viewBox="0 0 500 314"
      xmlns="http://www.w3.org/2000/svg"
    >
      <rect width="500" height="314" fill="#B87570" />
      <path d="M0 150C58 132 89 143 140 151c61 9 97-9 154-7 69 2 118 16 206-1v95H0v-88Z" fill="#D99D85" />
      <path d="M0 185c74-19 121-4 184 4 60 8 103-8 168-6 59 2 97 14 148 5v75H0v-78Z" fill="#C68B77" />
      <path d="M0 220c75-12 139-1 214 5 71 6 144-6 286-1v90H0v-94Z" fill="#A87968" />
      <path d="M0 249c79-11 138-2 211 4 86 7 172-5 289-1v62H0v-65Z" fill="#936D5E" />
      <path d="M0 267c99-9 139-1 215 5 78 7 173-4 285 0" stroke="#D7A27E" strokeWidth="5" />
      <path d="M0 286c96-8 145 1 219 6 85 5 163-4 281-1" stroke="#C49172" strokeWidth="4" />

      <path d="M54 177h161v69H54z" fill="#8C5D43" stroke="#332A2A" strokeWidth="4" />
      <path d="M62 243v28m21-28v28m25-28v28m26-28v28m27-28v28m26-28v28" stroke="#4A342E" strokeWidth="5" />
      <path d="M41 178c18-4-7-33-8-64 17 26 40 37 62 12 9-10 14-21 17-31 13 27 33 37 54 28 9-4 18-14 25-26-1 35-23 56-8 81H41v-7Z" fill="#342B2D" stroke="#D6AF67" strokeWidth="4" />
      <path d="M54 183h160m-149 10h139m-139 12h139" stroke="#D6AF67" strokeWidth="3" />
      <path d="M80 194v29m21-29v29m25-29v29m26-29v29m25-29v29" stroke="#48342D" strokeWidth="4" />
      <path d="M84 226h31v17H84zm44 0h31v17h-31zm44 0h24v17h-24z" fill="#3C2E2B" stroke="#D6AF67" strokeWidth="2" />
      <path d="M25 273h210" stroke="#D6AF67" strokeOpacity=".75" strokeWidth="3" />

      <path d="M251 314c6-40 9-69 27-91 14-17 32-26 56-31h56c25 7 44 17 58 37 15 21 21 49 25 85H251Z" fill="#70283F" />
      <path d="M310 222c18 14 38 20 57 20s40-7 58-21" stroke="#D9AE69" strokeWidth="3" />
      <path d="M344 186v30c7 12 28 12 35 0v-31" fill="#D99074" />
      <path d="M344 197c8 11 25 14 36 2" stroke="#9D5E52" strokeWidth="3" />

      <path d="M306 124c-1-30 20-58 52-59 35-2 58 25 57 62l-8 49c-6 28-23 46-47 46-25 0-44-20-50-47l-4-51Z" fill="#30282A" />
      <ellipse cx="357" cy="145" rx="43" ry="53" fill="#D99678" />
      <path d="M314 138c10-8 17-24 18-39 16 11 37 16 65 9 5 12 9 23 9 33l8-18c-2-36-26-60-57-60-32 0-53 22-57 58l14 17Z" fill="#34272B" />
      <path d="M331 141c8-6 17-7 25-3m18 0c8-4 17-3 24 3" stroke="#55332F" strokeLinecap="round" strokeWidth="4" />
      <path d="M338 151v3m42 0v-3" stroke="#34262A" strokeLinecap="round" strokeWidth="4" />
      <path d="M357 151c-2 10-7 17-5 21 3 3 8 3 12 0" stroke="#A76055" strokeLinecap="round" strokeWidth="3" />
      <path d="M343 179c9 8 22 8 31 0" stroke="#6D3439" strokeLinecap="round" strokeWidth="4" />
      <path d="M338 187c12 13 29 14 42 0" stroke="#F0C09B" strokeWidth="3" />
      <circle cx="357" cy="193" r="3" fill="#402A2D" />

      <path d="M314 116c-15-22-31-50-41-83 20 18 42 27 70 28 14 1 24 0 36-5-7 25-20 45-38 60" fill="#64243D" stroke="#3B2730" strokeWidth="4" />
      <path d="M400 116c16-23 33-50 47-82-23 17-46 26-72 27-13 1-24-1-36-5 7 24 19 43 37 59" fill="#64243D" stroke="#3B2730" strokeWidth="4" />
      <path d="M300 117c28 17 76 17 111 0l-8 19c-27 17-69 17-96 0l-7-19Z" fill="#3E2930" stroke="#D6AF67" strokeWidth="4" />
      <path d="M317 119c21 10 55 11 78 0m-62 13 5 4m12-2 2 4m12-4 2 4m12-7 4 3" stroke="#D6AF67" strokeLinecap="round" strokeWidth="3" />
      <path d="M330 213c16 10 41 11 57 0m-47 13 8 13m28-13-8 13" stroke="#D9AE69" strokeWidth="2" />
      <path d="M357 239v25m-6-12h12m-6 18v12" stroke="#D9AE69" strokeWidth="3" />
      <circle cx="357" cy="283" r="4" fill="#D9AE69" />
    </svg>
  )
}

function HomePage() {
  return (
    <main className="home-page">
      <section className="home-hero">
        <div className="home-container home-hero-layout">
          <div className="home-hero-copy">
            <p className="home-eyebrow">
              <Sparkles aria-hidden="true" size={7} />
              Adat Minangkabau / Catatan kaum
            </p>
            <h1>
              Rawat adat.
              <br />
              Jaga harta pusaka.
            </h1>
            <p className="home-lead">
              Banyak sengketa pusako berawal dari kurangnya pemahaman dan dokumentasi.
            </p>
            <p className="home-description">
              Pusako.AI membantu keluarga Minangkabau mencatat silsilah, memahami asal-usul
              harato, dan menyiapkan musyawarah kaum.
            </p>
            <Link className="home-hero-button" to="/ranji">
              Mulai Susun Ranji
              <ArrowRight aria-hidden="true" size={11} />
            </Link>
          </div>

          <aside aria-label="Sapaan Bundo Kanduang" className="home-sapa-card">
            <div className="home-sapa-heading">
              <span>Pusako.AI / Sapa Bundo</span>
              <span>01 <i aria-hidden="true">✦</i></span>
            </div>
            <BundoIllustration />
            <div className="home-sapa-caption">
              <p>Bundo Kanduang</p>
              <blockquote>“Apo kaba? Mari mulai dari cerita keluarga.”</blockquote>
            </div>
          </aside>
        </div>
      </section>

      <section className="home-container home-steps">
        <p className="home-eyebrow">01 / Langkah awal</p>
        <h2 className="home-section-title">Dari cerita, jadi catatan kaum</h2>
        <div className="home-feature-grid">
          {homeFeatures.map((feature) => <FeatureCard key={feature.number} {...feature} />)}
        </div>
      </section>

      <section className="home-container home-heritage">
        <p className="home-eyebrow">02 / Kenali adat</p>
        <h2 className="home-section-title">Pusako Tinggi vs Pusako Rendah</h2>
        <div className="home-heritage-grid">
          {inheritanceTypes.map((item, index) => (
            <article className={`home-heritage-card${index === 0 ? ' home-heritage-card-highlight' : ''}`} key={item.title}>
              <h3><span aria-hidden="true">◆</span>{item.title}</h3>
              <p>{item.description}</p>
              <p className="home-heritage-example">{item.example}</p>
            </article>
          ))}
        </div>
        <aside className="home-adat-note">
          <h3>Adat Salingka Nagari</h3>
          <p>Praktik dan ketentuan adat dapat berbeda antar nagari.</p>
        </aside>
      </section>
    </main>
  )
}

export default HomePage
