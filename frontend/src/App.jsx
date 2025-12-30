import { useState, useEffect } from 'react'
import axios from 'axios'
import ShortcutCard from './components/ShortcutCard'
import Settings from './components/Settings'
import ActionMenu from './components/ActionMenu'
import { Settings as SettingsIcon, Keyboard } from 'lucide-react'
import './App.css'

function App() {
  const [shortcuts, setShortcuts] = useState([])
  const [showOverlay, setShowOverlay] = useState(false)

  const fetchShortcuts = async () => {
    try {
      const res = await axios.get('http://localhost:8000/shortcuts')
      setShortcuts(res.data)
    } catch (err) {
      console.error("Failed to fetch shortcuts", err)
    }
  }

  useEffect(() => {
    fetchShortcuts()

    // Listen for a custom event or check query param if triggered by global shortcut
    // For demo, we can just toggle overlay with a button or key
    const handleKeyDown = (e) => {
      // Internal web app shortcut
      if (e.ctrlKey && e.code === 'Space') {
        setShowOverlay(prev => !prev)
      }
    }
    window.addEventListener('keydown', handleKeyDown)
    return () => window.removeEventListener('keydown', handleKeyDown)
  }, [])

  const handleDelete = async (key) => {
    try {
      await axios.delete(`http://localhost:8000/shortcuts/${encodeURIComponent(key)}`)
      fetchShortcuts()
    } catch (err) {
      alert("Failed to delete")
    }
  }

  return (
    <div className="app-container">
      {/* Overlay Mode */}
      {showOverlay && <ActionMenu onClose={() => setShowOverlay(false)} />}

      <div className="dashboard">
        <header style={{ marginBottom: '3rem', borderBottom: '1px solid var(--border-color)', paddingBottom: '1rem' }}>
          <h1 style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', color: 'var(--primary-color)' }}>
            <Keyboard size={32} /> Smart PC Assistant
          </h1>
          <p style={{ color: 'var(--text-secondary)' }}>
            Manage your global shortcuts and AI preferences. <br />
            <small>Press <b>Ctrl+Space</b> anywhere in this window to test the Assistant Menu.</small>
          </p>
        </header>

        <section>
          <h2 style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <SettingsIcon size={24} color="var(--accent-color)" /> Active Shortcuts
          </h2>

          <div className="shortcut-list">
            {shortcuts.length === 0 ? (
              <p style={{ color: 'var(--text-secondary)', fontStyle: 'italic' }}>No custom shortcuts added yet.</p>
            ) : (
              shortcuts.map(s => (
                <ShortcutCard key={s.key} shortcut={s} onDelete={handleDelete} />
              ))
            )}
          </div>
        </section>

        <Settings onAdd={fetchShortcuts} />
      </div>
    </div>
  )
}

export default App
