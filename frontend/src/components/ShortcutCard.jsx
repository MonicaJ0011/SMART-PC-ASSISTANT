import React from 'react';
import { Trash2 } from 'lucide-react';
import { motion } from 'framer-motion';

const ShortcutCard = ({ shortcut, onDelete }) => {
    return (
        <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.9 }}
            className="shortcut-item"
        >
            <div style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
                <span className="kbd">{shortcut.key}</span>
                <span style={{ color: 'var(--text-secondary)' }}>→</span>
                <span style={{ fontWeight: 500 }}>{shortcut.action}</span>
            </div>
            <button
                onClick={() => onDelete(shortcut.key)}
                style={{ color: '#ef4444', background: 'transparent' }}
                title="Remove Shortcut"
            >
                <Trash2 size={18} />
            </button>
        </motion.div>
    );
};

export default ShortcutCard;
