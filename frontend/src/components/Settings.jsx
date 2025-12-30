import React, { useState } from 'react';
import axios from 'axios';
import { Plus } from 'lucide-react';

const Settings = ({ onAdd }) => {
    const [key, setKey] = useState("");
    const [action, setAction] = useState("copy");

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (!key) return;

        const newShortcut = { key, action, description: "Custom" };
        try {
            await axios.post('http://localhost:8000/shortcuts', newShortcut);
            onAdd(); // Refresh parent
            setKey("");
        } catch (err) {
            alert("Failed to add shortcut");
        }
    };

    return (
        <div style={{ marginTop: '2rem', padding: '1.5rem', background: 'var(--surface-color)', borderRadius: 'var(--radius-lg)' }}>
            <h3>Add New Shortcut</h3>
            <form onSubmit={handleSubmit} style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
                <input
                    className="search-bar"
                    placeholder="Keys (e.g. ctrl+alt+k)"
                    value={key}
                    onChange={(e) => setKey(e.target.value)}
                    style={{ flex: 1 }}
                />
                <select
                    className="search-bar"
                    style={{ flex: 1 }}
                    value={action}
                    onChange={(e) => setAction(e.target.value)}
                >
                    <option value="copy">Copy</option>
                    <option value="paste">Paste</option>
                    <option value="screenshot">Screenshot</option>
                    <option value="undo">Undo</option>
                    <option value="save">Save</option>
                    <option value="zoom_in">Zoom In</option>
                    <option value="zoom_out">Zoom Out</option>
                    <option value="open_notepad">Open Notepad</option>
                </select>
                <button
                    type="submit"
                    style={{
                        background: 'var(--primary-color)',
                        color: 'white',
                        padding: '0 2rem',
                        borderRadius: 'var(--radius-md)',
                        fontWeight: 600,
                        display: 'flex',
                        alignItems: 'center',
                        gap: '0.5rem'
                    }}
                >
                    <Plus size={20} /> Add
                </button>
            </form>
        </div>
    );
};

export default Settings;
