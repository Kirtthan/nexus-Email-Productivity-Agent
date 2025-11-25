import React, { useState, useEffect } from 'react';
import { promptAPI } from '../services/api';
import Icon from './Icon';
import './PromptBrain.css';

const PromptBrain = () => {
    const [prompts, setPrompts] = useState([]);
    const [selectedPrompt, setSelectedPrompt] = useState(null);
    const [editedText, setEditedText] = useState('');
    const [loading, setLoading] = useState(true);
    const [saving, setSaving] = useState(false);
    const [saveMessage, setSaveMessage] = useState('');

    useEffect(() => {
        loadPrompts();
    }, []);

    const loadPrompts = async () => {
        try {
            setLoading(true);
            const data = await promptAPI.getAll();
            setPrompts(data);
            if (data.length > 0) {
                setSelectedPrompt(data[0]);
                setEditedText(data[0].template_text);
            }
        } catch (error) {
            console.error('Failed to load prompts:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleSelectPrompt = (prompt) => {
        setSelectedPrompt(prompt);
        setEditedText(prompt.template_text);
        setSaveMessage('');
    };

    const handleSave = async () => {
        if (!selectedPrompt) return;

        setSaving(true);
        setSaveMessage('');

        try {
            await promptAPI.update(selectedPrompt.slug, {
                template_text: editedText
            });
            setSaveMessage('Saved successfully!');

            // Reload prompts to get updated data
            await loadPrompts();

            // Clear message after 3 seconds
            setTimeout(() => setSaveMessage(''), 3000);
        } catch (error) {
            console.error('Failed to save prompt:', error);
            setSaveMessage('Failed to save');
        } finally {
            setSaving(false);
        }
    };

    const handleReset = () => {
        if (selectedPrompt) {
            setEditedText(selectedPrompt.template_text);
            setSaveMessage('');
        }
    };

    const getCategoryIcon = (category) => {
        switch (category) {
            case 'Categorization': return <Icon name="tag" size={16} />;
            case 'Action Items': return <Icon name="checkCircle" size={16} />;
            case 'Auto-Reply': return <Icon name="send" size={16} />;
            case 'Summarization': return <Icon name="document" size={16} />;
            default: return <Icon name="document" size={16} />;
        }
    };

    if (loading) {
        return (
            <div className="prompt-brain">
                <div className="prompt-brain-header">
                    <h3><Icon name="brain" size={20} /> Prompt Brain</h3>
                </div>
                <div className="shimmer" style={{ height: '400px', margin: '16px', borderRadius: '10px' }}></div>
            </div>
        );
    }

    return (
        <div className="prompt-brain">
            <div className="prompt-brain-header">
                <h3><Icon name="brain" size={20} /> Prompt Brain</h3>
                <p>Customize how the agent processes your emails</p>
            </div>

            <div className="prompt-list">
                {prompts.map((prompt) => (
                    <button
                        key={prompt.slug}
                        className={`prompt-item ${selectedPrompt?.slug === prompt.slug ? 'active' : ''}`}
                        onClick={() => handleSelectPrompt(prompt)}
                    >
                        <span className="prompt-icon">{getCategoryIcon(prompt.category)}</span>
                        <div className="prompt-info">
                            <div className="prompt-name">{prompt.name}</div>
                            <div className="prompt-category">{prompt.category}</div>
                        </div>
                        {prompt.is_default && <span className="default-badge">Default</span>}
                    </button>
                ))}
            </div>

            {selectedPrompt && (
                <div className="prompt-editor fade-in">
                    <div className="editor-header">
                        <h4>{selectedPrompt.name}</h4>
                        <div className="editor-actions">
                            <button
                                className="btn btn-ghost"
                                onClick={handleReset}
                                disabled={saving}
                            >
                                Reset
                            </button>
                            <button
                                className="btn btn-primary"
                                onClick={handleSave}
                                disabled={saving || editedText === selectedPrompt.template_text}
                            >
                                {saving ? 'Saving...' : 'Save Changes'}
                            </button>
                        </div>
                    </div>

                    {saveMessage && (
                        <div className={`save-message ${saveMessage.includes('successfully') ? 'success' : 'error'} fade-in`}>
                            {saveMessage.includes('successfully') ? <Icon name="checkCircle" size={16} /> : <Icon name="xCircle" size={16} />}
                            {saveMessage}
                        </div>
                    )}

                    <textarea
                        className="prompt-textarea"
                        value={editedText}
                        onChange={(e) => setEditedText(e.target.value)}
                        placeholder="Enter your prompt template..."
                        rows={15}
                    />

                    <div className="prompt-help">
                        <Icon name="lightbulb" size={16} />
                        <strong>Tip:</strong> Changes to this prompt will immediately affect how the agent processes emails.
                        Define custom categories, rules, or tone preferences to personalize the agent's behavior.
                    </div>
                </div>
            )}
        </div>
    );
};

export default PromptBrain;
