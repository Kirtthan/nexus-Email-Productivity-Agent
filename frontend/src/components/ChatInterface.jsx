import React, { useState } from 'react';
import { chatAPI } from '../services/api';
import Icon from './Icon';
import './ChatInterface.css';

const ChatInterface = ({ selectedEmailId }) => {
    const [messages, setMessages] = useState([]);
    const [inputValue, setInputValue] = useState('');
    const [loading, setLoading] = useState(false);

    const suggestedQueries = [
        "Show me all urgent emails",
        "What tasks do I need to do?",
        "Summarize today's emails",
        "Find emails from clients",
        "What's the most important email?",
    ];

    const handleSendMessage = async (query = inputValue) => {
        if (!query.trim()) return;

        // Add user message
        const userMessage = { role: 'user', content: query };
        setMessages(prev => [...prev, userMessage]);
        setInputValue('');
        setLoading(true);

        try {
            const result = await chatAPI.query(query, selectedEmailId);
            const assistantMessage = { role: 'assistant', content: result.response };
            setMessages(prev => [...prev, assistantMessage]);
        } catch (error) {
            console.error('Chat query failed:', error);
            const errorMessage = {
                role: 'assistant',
                content: "I'm unable to process that request. Please try again."
            };
            setMessages(prev => [...prev, errorMessage]);
        } finally {
            setLoading(false);
        }
    };

    const handleKeyPress = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSendMessage();
        }
    };

    return (
        <div className="chat-interface">
            <div className="chat-header">
                <h3><Icon name="chat" size={20} /> Email Agent Chat</h3>
                <p>Ask questions about your inbox in natural language</p>
            </div>

            {messages.length === 0 && (
                <div className="chat-welcome fade-in">
                    <h4>Try asking:</h4>
                    <div className="suggested-queries">
                        {suggestedQueries.map((query, idx) => (
                            <button
                                key={idx}
                                className="suggested-query-btn"
                                onClick={() => handleSendMessage(query)}
                            >
                                {query}
                            </button>
                        ))}
                    </div>
                </div>
            )}

            <div className="chat-messages">
                {messages.map((message, idx) => (
                    <div key={idx} className={`chat-message ${message.role} fade-in`}>
                        <div className="message-avatar">
                            {message.role === 'user' ? <Icon name="user" size={18} /> : <Icon name="bot" size={18} />}
                        </div>
                        <div className="message-content">
                            <pre>{message.content}</pre>
                        </div>
                    </div>
                ))}
                {loading && (
                    <div className="chat-message assistant fade-in">
                        <div className="message-avatar"><Icon name="bot" size={18} /></div>
                        <div className="message-content shimmer" style={{ height: '60px', borderRadius: '8px' }}></div>
                    </div>
                )}
            </div>

            <div className="chat-input-container">
                <textarea
                    className="chat-input"
                    placeholder="Ask about your emails..."
                    value={inputValue}
                    onChange={(e) => setInputValue(e.target.value)}
                    onKeyPress={handleKeyPress}
                    rows={2}
                />
                <button
                    className="btn btn-primary send-btn"
                    onClick={() => handleSendMessage()}
                    disabled={loading || !inputValue.trim()}
                >
                    Send
                </button>
            </div>
        </div>
    );
};

export default ChatInterface;
