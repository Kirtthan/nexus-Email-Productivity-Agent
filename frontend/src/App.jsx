import React, { useState } from 'react';
import EmailList from './components/EmailList';
import EmailDetail from './components/EmailDetail';
import ChatInterface from './components/ChatInterface';
import PromptBrain from './components/PromptBrain';
import Icon from './components/Icon';
import './App.css';

function App() {
    const [selectedEmail, setSelectedEmail] = useState(null);
    const [activeView, setActiveView] = useState('detail'); // 'detail', 'chat', 'prompts'

    const handleSelectEmail = (email) => {
        setSelectedEmail(email);
        setActiveView('detail');
    };

    const renderRightPanel = () => {
        switch (activeView) {
            case 'detail':
                return <EmailDetail email={selectedEmail} />;
            case 'chat':
                return <ChatInterface selectedEmailId={selectedEmail?.id} />;
            case 'prompts':
                return <PromptBrain />;
            default:
                return <EmailDetail email={selectedEmail} />;
        }
    };

    return (
        <div className="app">
            {/* Header */}
            <header className="app-header">
                <div className="header-left">
                    <h1 className="app-title">Nexus</h1>
                    <span className="app-subtitle">Email Productivity Agent</span>
                </div>
                <div className="header-right">
                    <button
                        className={`view-toggle-btn ${activeView === 'detail' ? 'active' : ''}`}
                        onClick={() => setActiveView('detail')}
                    >
                        <Icon name="email" size={18} />
                        Email
                    </button>
                    <button
                        className={`view-toggle-btn ${activeView === 'chat' ? 'active' : ''}`}
                        onClick={() => setActiveView('chat')}
                    >
                        <Icon name="chat" size={18} />
                        Chat
                    </button>
                    <button
                        className={`view-toggle-btn ${activeView === 'prompts' ? 'active' : ''}`}
                        onClick={() => setActiveView('prompts')}
                    >
                        <Icon name="brain" size={18} />
                        Prompts
                    </button>
                </div>
            </header>

            {/* Main Content - 2 Column Layout */}
            <div className="app-content">
                <div className="left-panel">
                    <EmailList
                        onSelectEmail={handleSelectEmail}
                        selectedEmailId={selectedEmail?.id}
                    />
                </div>
                <div className="right-panel">
                    {renderRightPanel()}
                </div>
            </div>
        </div>
    );
}

export default App;
