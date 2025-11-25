import React, { useState, useEffect } from 'react';
import { emailAPI } from '../services/api';
import './EmailList.css';

const EmailList = ({ onSelectEmail, selectedEmailId }) => {
    const [emails, setEmails] = useState([]);
    const [loading, setLoading] = useState(true);
    const [searchTerm, setSearchTerm] = useState('');
    const [filterUnread, setFilterUnread] = useState(false);

    useEffect(() => {
        loadEmails();
    }, [filterUnread]);

    const loadEmails = async () => {
        try {
            setLoading(true);
            const filters = filterUnread ? { is_read: false } : {};
            const data = await emailAPI.getAll(filters);
            // Sort by timestamp, newest first
            const sorted = data.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
            setEmails(sorted);
        } catch (error) {
            console.error('Failed to load emails:', error);
        } finally {
            setLoading(false);
        }
    };

    const filteredEmails = emails.filter(email =>
        email.subject.toLowerCase().includes(searchTerm.toLowerCase()) ||
        email.sender.toLowerCase().includes(searchTerm.toLowerCase()) ||
        email.body.toLowerCase().includes(searchTerm.toLowerCase())
    );

    const formatTimestamp = (timestamp) => {
        const date = new Date(timestamp);
        const now = new Date();
        const diffMs = now - date;
        const diffMins = Math.floor(diffMs / 60000);
        const diffHours = Math.floor(diffMs / 3600000);
        const diffDays = Math.floor(diffMs / 86400000);

        if (diffMins < 60) return `${diffMins}m ago`;
        if (diffHours < 24) return `${diffHours}h ago`;
        if (diffDays < 7) return `${diffDays}d ago`;
        return date.toLocaleDateString();
    };

    const getCategoryBadge = (email) => {
        if (email.labels.includes('urgent') || email.labels.includes('critical')) {
            return <span className="badge badge-urgent">Urgent</span>;
        }
        if (email.labels.includes('important')) {
            return <span className="badge badge-important">Important</span>;
        }
        if (email.labels.includes('action-required')) {
            return <span className="badge badge-todo">Action Required</span>;
        }
        if (email.labels.includes('newsletter')) {
            return <span className="badge badge-newsletter">Newsletter</span>;
        }
        return null;
    };

    if (loading) {
        return (
            <div className="email-list">
                <div className="email-list-header">
                    <h2>Inbox</h2>
                </div>
                <div className="loading-state shimmer" style={{ height: '400px', margin: '16px' }}></div>
            </div>
        );
    }

    return (
        <div className="email-list">
            <div className="email-list-header">
                <h2>Inbox</h2>
                <span className="email-count">{filteredEmails.length} emails</span>
            </div>

            <div className="email-list-controls">
                <input
                    type="text"
                    className="input search-input"
                    placeholder="Search emails..."
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                />
                <label className="filter-checkbox">
                    <input
                        type="checkbox"
                        checked={filterUnread}
                        onChange={(e) => setFilterUnread(e.target.checked)}
                    />
                    <span>Unread only</span>
                </label>
            </div>

            <div className="email-list-items">
                {filteredEmails.map((email) => (
                    <div
                        key={email.id}
                        className={`email-item ${selectedEmailId === email.id ? 'selected' : ''} ${!email.is_read ? 'unread' : ''} fade-in`}
                        onClick={() => onSelectEmail(email)}
                    >
                        <div className="email-item-header">
                            <div className="email-sender">{email.sender}</div>
                            <div className="email-time">{formatTimestamp(email.timestamp)}</div>
                        </div>
                        <div className="email-subject">
                            {!email.is_read && <span className="unread-dot"></span>}
                            {email.subject}
                        </div>
                        <div className="email-preview">
                            {email.body.substring(0, 100)}...
                        </div>
                        <div className="email-labels">
                            {getCategoryBadge(email)}
                            {email.labels.slice(0, 2).map((label, idx) => (
                                <span key={idx} className="label-tag">{label}</span>
                            ))}
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default EmailList;
