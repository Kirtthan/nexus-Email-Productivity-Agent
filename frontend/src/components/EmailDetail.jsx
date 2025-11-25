import React, { useState } from 'react';
import { emailAPI } from '../services/api';
import Icon from './Icon';
import './EmailDetail.css';

const EmailDetail = ({ email, onRefresh }) => {
    const [loading, setLoading] = useState(false);
    const [categorization, setCategorization] = useState(null);
    const [actionItems, setActionItems] = useState(null);
    const [summary, setSummary] = useState(null);
    const [drafts, setDrafts] = useState(null);
    const [activeTab, setActiveTab] = useState('content');

    if (!email) {
        return (
            <div className="email-detail empty-state">
                <div className="empty-state-content">
                    <Icon name="inbox" size={48} color="var(--text-tertiary)" />
                    <h3>Select an email</h3>
                    <p>Choose an email from the list to view details and use AI features</p>
                </div>
            </div>
        );
    }

    const handleCategorize = async () => {
        setLoading(true);
        try {
            const result = await emailAPI.categorize(email.id);
            setCategorization(result);
            setActiveTab('categorization');
        } catch (error) {
            console.error('Categorization failed:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleExtractActions = async () => {
        setLoading(true);
        try {
            const result = await emailAPI.extractActions(email.id);
            setActionItems(result);
            setActiveTab('actions');
        } catch (error) {
            console.error('Action extraction failed:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleSummarize = async () => {
        setLoading(true);
        try {
            const result = await emailAPI.summarize(email.id);
            setSummary(result);
            setActiveTab('summary');
        } catch (error) {
            console.error('Summarization failed:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleGenerateDrafts = async () => {
        setLoading(true);
        try {
            const result = await emailAPI.generateDrafts(email.id);
            setDrafts(result);
            setActiveTab('drafts');
        } catch (error) {
            console.error('Draft generation failed:', error);
        } finally {
            setLoading(false);
        }
    };

    const formatTimestamp = (timestamp) => {
        return new Date(timestamp).toLocaleString('en-US', {
            weekday: 'short',
            year: 'numeric',
            month: 'short',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        });
    };

    return (
        <div className="email-detail">
            {/* Email Header */}
            <div className="email-detail-header">
                <div className="email-meta">
                    <h2 className="email-detail-subject">{email.subject}</h2>
                    <div className="email-detail-info">
                        <div className="sender-info">
                            <span className="sender-label">From:</span>
                            <span className="sender-email">{email.sender}</span>
                        </div>
                        <div className="timestamp-info">{formatTimestamp(email.timestamp)}</div>
                    </div>
                    {email.labels.length > 0 && (
                        <div className="email-detail-labels">
                            {email.labels.map((label, idx) => (
                                <span key={idx} className="label-tag">{label}</span>
                            ))}
                        </div>
                    )}
                </div>
            </div>

            {/* Action Buttons */}
            <div className="email-actions">
                <button className="btn btn-primary" onClick={handleCategorize} disabled={loading}>
                    <Icon name="tag" size={16} />
                    Categorize
                </button>
                <button className="btn btn-primary" onClick={handleExtractActions} disabled={loading}>
                    <Icon name="checkCircle" size={16} />
                    Extract Actions
                </button>
                <button className="btn btn-primary" onClick={handleSummarize} disabled={loading}>
                    <Icon name="document" size={16} />
                    Summarize
                </button>
                <button className="btn btn-secondary" onClick={handleGenerateDrafts} disabled={loading}>
                    <Icon name="send" size={16} />
                    Draft Reply
                </button>
            </div>

            {/* Tabs */}
            <div className="email-tabs">
                <button
                    className={`tab ${activeTab === 'content' ? 'active' : ''}`}
                    onClick={() => setActiveTab('content')}
                >
                    Content
                </button>
                {categorization && (
                    <button
                        className={`tab ${activeTab === 'categorization' ? 'active' : ''}`}
                        onClick={() => setActiveTab('categorization')}
                    >
                        Categorization
                    </button>
                )}
                {actionItems && (
                    <button
                        className={`tab ${activeTab === 'actions' ? 'active' : ''}`}
                        onClick={() => setActiveTab('actions')}
                    >
                        Action Items
                    </button>
                )}
                {summary && (
                    <button
                        className={`tab ${activeTab === 'summary' ? 'active' : ''}`}
                        onClick={() => setActiveTab('summary')}
                    >
                        Summary
                    </button>
                )}
                {drafts && (
                    <button
                        className={`tab ${activeTab === 'drafts' ? 'active' : ''}`}
                        onClick={() => setActiveTab('drafts')}
                    >
                        Drafts
                    </button>
                )}
            </div>

            {/* Content Area */}
            <div className="email-content-area">
                {loading && (
                    <div className="loading-overlay">
                        <div className="shimmer" style={{ height: '200px', borderRadius: '10px' }}></div>
                    </div>
                )}

                {!loading && activeTab === 'content' && (
                    <div className="email-body fade-in">
                        <pre>{email.body}</pre>
                    </div>
                )}

                {!loading && activeTab === 'categorization' && categorization && (
                    <div className="result-card fade-in">
                        <h3><Icon name="barChart" size={20} /> Email Categorization</h3>
                        <div className="result-item">
                            <span className="result-label">Category:</span>
                            <span className={`badge badge-${categorization.category.toLowerCase()}`}>
                                {categorization.category}
                            </span>
                        </div>
                        <div className="result-item">
                            <span className="result-label">Urgency:</span>
                            <span className={`badge badge-${categorization.urgency}`}>
                                {categorization.urgency}
                            </span>
                        </div>
                        <div className="result-item">
                            <span className="result-label">Reason:</span>
                            <p>{categorization.reason}</p>
                        </div>
                    </div>
                )}

                {!loading && activeTab === 'actions' && actionItems && (
                    <div className="result-card fade-in">
                        <h3><Icon name="checkCircle" size={20} /> Action Items</h3>
                        {actionItems.action_items.length === 0 ? (
                            <p className="no-items">No action items found in this email.</p>
                        ) : (
                            <div className="action-items-list">
                                {actionItems.action_items.map((item, idx) => (
                                    <div key={idx} className="action-item-card">
                                        <div className="action-task">{item.task}</div>
                                        {item.deadline && (
                                            <div className="action-meta">
                                                <Icon name="calendar" size={14} />
                                                <span>Deadline: {item.deadline}</span>
                                            </div>
                                        )}
                                        {item.assignee && (
                                            <div className="action-meta">
                                                <Icon name="user" size={14} />
                                                <span>Assignee: {item.assignee}</span>
                                            </div>
                                        )}
                                    </div>
                                ))}
                            </div>
                        )}
                    </div>
                )}

                {!loading && activeTab === 'summary' && summary && (
                    <div className="result-card fade-in">
                        <h3><Icon name="document" size={20} /> Email Summary</h3>
                        <div className="summary-section">
                            <h4>TL;DR</h4>
                            <p className="tldr">{summary.tldr}</p>
                        </div>
                        <div className="summary-section">
                            <h4>Full Summary</h4>
                            <p>{summary.summary}</p>
                        </div>
                    </div>
                )}

                {!loading && activeTab === 'drafts' && drafts && (
                    <div className="drafts-container fade-in">
                        <h3><Icon name="send" size={20} /> Draft Replies</h3>
                        <div className="drafts-grid">
                            {drafts.options.map((draft, idx) => (
                                <div key={idx} className="draft-card scale-in">
                                    <div className="draft-header">
                                        <span className={`draft-tone-badge tone-${draft.tone}`}>
                                            {draft.tone}
                                        </span>
                                    </div>
                                    <div className="draft-subject">
                                        <strong>Subject:</strong> {draft.subject}
                                    </div>
                                    <div className="draft-body">
                                        <pre>{draft.body}</pre>
                                    </div>
                                    {draft.suggested_follow_ups && draft.suggested_follow_ups.length > 0 && (
                                        <div className="draft-follow-ups">
                                            <strong>Suggested follow-ups:</strong>
                                            <ul>
                                                {draft.suggested_follow_ups.map((followUp, i) => (
                                                    <li key={i}>{followUp}</li>
                                                ))}
                                            </ul>
                                        </div>
                                    )}
                                    <button className="btn btn-ghost" onClick={() => navigator.clipboard.writeText(draft.body)}>
                                        <Icon name="clipboard" size={14} />
                                        Copy to Clipboard
                                    </button>
                                </div>
                            ))}
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
};

export default EmailDetail;
