from datetime import datetime, timedelta
from typing import List, Optional
from models import Email, ActionItem
import random


def generate_mock_emails() -> List[Email]:
    """Generate 20+ diverse, realistic mock emails"""
    
    emails = [
        # URGENT CLIENT EMAIL
        Email(
            id=1,
            sender="sarah.johnson@techcorp.com",
            recipients=["you@company.com"],
            subject="URGENT: Q4 Product Launch Timeline",
            body="""Hi,

We need to finalize the Q4 product launch timeline by end of this week. The stakeholders are waiting for our confirmation on the January 15th date.

Can you review the attached roadmap and confirm by Friday? If you have any concerns, let's schedule a call ASAP.

Key deliverables:
- Marketing materials: Dec 20
- Beta testing: Jan 5
- Final launch: Jan 15

Thanks,
Sarah""",
            timestamp=datetime.now() - timedelta(hours=2),
            thread_id="thread_001",
            labels=["client", "urgent"],
            is_read=False
        ),
        
        # INTERNAL TEAM MESSAGE
        Email(
            id=2,
            sender="john.doe@mycompany.com",
            recipients=["you@company.com", "team@mycompany.com"],
            subject="Team Standup Notes - Nov 25",
            body="""Team,

Quick recap from today's standup:

✅ Completed:
- API integration testing
- UI mockups approved

🔄 In Progress:
- Database migration (John)
- Frontend components (Lisa)

⚠️ Blockers:
- Waiting for design assets from marketing

Next standup: Tomorrow 10 AM

John""",
            timestamp=datetime.now() - timedelta(hours=5),
            thread_id="thread_002",
            labels=["internal", "team"],
            is_read=True
        ),
        
        # NEWSLETTER
        Email(
            id=3,
            sender="newsletter@techweekly.com",
            recipients=["you@company.com"],
            subject="🚀 This Week in Tech: AI Breakthroughs & Startup News",
            body="""Welcome to Tech Weekly!

This week's highlights:

🤖 AI & Machine Learning
- OpenAI announces GPT-5 development
- Google's new AI chip breaks performance records

💼 Startup Scene
- FinTech startup raises $50M Series B
- New accelerator program for AI companies

📊 Industry Trends
- Remote work statistics for 2024
- Cloud computing market growth

Read more at techweekly.com

Unsubscribe | Preferences""",
            timestamp=datetime.now() - timedelta(days=1),
            labels=["newsletter"],
            is_read=False
        ),
        
        # MEETING REQUEST
        Email(
            id=4,
            sender="lisa.chen@partner.com",
            recipients=["you@company.com"],
            subject="Meeting Request: Partnership Discussion",
            body="""Hi,

I'd like to schedule a meeting to discuss potential partnership opportunities between our companies.

Would you be available next week for a 30-minute call? I'm flexible on timing.

Proposed agenda:
- Company introductions
- Collaboration opportunities
- Next steps

Looking forward to connecting!

Best,
Lisa Chen
Business Development Manager""",
            timestamp=datetime.now() - timedelta(hours=8),
            labels=["meeting"],
            is_read=False
        ),
        
        # SPAM/PROMOTION
        Email(
            id=5,
            sender="deals@superstore.com",
            recipients=["you@company.com"],
            subject="🎉 BLACK FRIDAY SALE - 70% OFF EVERYTHING!!!",
            body="""DON'T MISS OUT!!!

BLACK FRIDAY MEGA SALE
70% OFF EVERYTHING IN STORE

⏰ LIMITED TIME ONLY ⏰

Shop now: superstore.com/sale

FREE SHIPPING ON ALL ORDERS
USE CODE: BLACKFRIDAY70

This offer expires in 24 hours!

Click here to shop now!!!""",
            timestamp=datetime.now() - timedelta(hours=12),
            labels=["promotion", "spam"],
            is_read=False
        ),
        
        # ACTION ITEMS EMAIL
        Email(
            id=6,
            sender="project.manager@mycompany.com",
            recipients=["you@company.com", "dev-team@mycompany.com"],
            subject="Action Items from Client Meeting",
            body="""Team,

Following up on yesterday's client meeting. Here are the action items:

1. Update API documentation - Assigned to: Alex - Due: Nov 30
2. Fix login bug reported by client - Assigned to: You - Due: Nov 27
3. Prepare demo for next meeting - Assigned to: Sarah - Due: Dec 1
4. Review security audit report - Assigned to: Mike - Due: Nov 29

Please confirm you've noted these deadlines.

Thanks,
Project Manager""",
            timestamp=datetime.now() - timedelta(hours=15),
            thread_id="thread_003",
            labels=["work", "action-required"],
            is_read=True
        ),
        
        # VENDOR EMAIL
        Email(
            id=7,
            sender="billing@cloudservices.com",
            recipients=["you@company.com"],
            subject="Invoice #12345 - November 2024",
            body="""Dear Customer,

Your invoice for November 2024 is now available.

Invoice Number: #12345
Amount Due: $2,450.00
Due Date: December 10, 2024

Services:
- Cloud Hosting: $1,200
- Database Services: $800
- Support Plan: $450

View invoice: cloudservices.com/invoices/12345

Payment methods: Credit card, Bank transfer

Questions? Contact billing@cloudservices.com

Thank you for your business!""",
            timestamp=datetime.now() - timedelta(days=2),
            labels=["vendor", "billing"],
            is_read=True
        ),
        
        # URGENT DEADLINE
        Email(
            id=8,
            sender="ceo@mycompany.com",
            recipients=["you@company.com", "leadership@mycompany.com"],
            subject="URGENT: Board Presentation - Need Your Input",
            body="""Team,

I'm presenting to the board on Friday and need your input on the Q4 metrics ASAP.

Please send me:
- Revenue numbers for your department
- Key achievements this quarter
- Challenges and mitigation strategies

Deadline: Tomorrow 5 PM (Nov 26)

This is critical for our board meeting. Please prioritize.

Thanks,
CEO""",
            timestamp=datetime.now() - timedelta(hours=3),
            labels=["urgent", "leadership"],
            is_read=False
        ),
        
        # CUSTOMER SUPPORT
        Email(
            id=9,
            sender="customer@clientcompany.com",
            recipients=["support@company.com"],
            subject="Help: Unable to access dashboard",
            body="""Hi Support Team,

I'm unable to access my dashboard since this morning. When I try to login, I get an error message: "Session expired".

I've tried:
- Clearing browser cache
- Using different browsers
- Resetting my password

Nothing works. This is urgent as I need to access reports for a meeting in 2 hours.

My account email: customer@clientcompany.com

Please help!

Thanks""",
            timestamp=datetime.now() - timedelta(hours=1),
            labels=["support", "urgent"],
            is_read=False
        ),
        
        # INTERNAL ANNOUNCEMENT
        Email(
            id=10,
            sender="hr@mycompany.com",
            recipients=["all@mycompany.com"],
            subject="Company Holiday Party - December 15th",
            body="""Dear Team,

We're excited to announce our annual holiday party!

📅 Date: December 15, 2024
🕐 Time: 6:00 PM - 10:00 PM
📍 Location: Grand Hotel Ballroom

Highlights:
- Dinner & drinks
- Live music
- Awards ceremony
- Secret Santa gift exchange

RSVP by December 1st: hr.portal.com/holiday-party

Plus-ones are welcome!

Looking forward to celebrating with you all!

HR Team""",
            timestamp=datetime.now() - timedelta(days=3),
            labels=["internal", "announcement"],
            is_read=True
        ),
        
        # FOLLOW-UP EMAIL
        Email(
            id=11,
            sender="sales@prospect.com",
            recipients=["you@company.com"],
            subject="Re: Following up on our demo",
            body="""Hi,

Just following up on the product demo we had last week. Have you had a chance to discuss with your team?

I'd love to answer any questions and help you move forward with a trial.

Would next Tuesday work for a quick 15-minute call?

Best regards,
Sales Team""",
            timestamp=datetime.now() - timedelta(hours=20),
            thread_id="thread_004",
            labels=["sales", "follow-up"],
            is_read=False
        ),
        
        # TECHNICAL ALERT
        Email(
            id=12,
            sender="alerts@monitoring.com",
            recipients=["devops@mycompany.com"],
            subject="⚠️ Server Alert: High CPU Usage Detected",
            body="""ALERT: High CPU Usage

Server: prod-server-01
CPU Usage: 95%
Memory: 78%
Time: 2024-11-25 14:30 UTC

Recommended Actions:
1. Check running processes
2. Review recent deployments
3. Scale resources if needed

View dashboard: monitoring.com/alerts/12345

Auto-generated alert - Do not reply""",
            timestamp=datetime.now() - timedelta(minutes=30),
            labels=["alert", "technical"],
            is_read=False
        ),
        
        # CONFERENCE INVITATION
        Email(
            id=13,
            sender="events@techconf.com",
            recipients=["you@company.com"],
            subject="You're Invited: Tech Summit 2025",
            body="""Dear Professional,

You're invited to Tech Summit 2025!

📅 March 15-17, 2025
📍 San Francisco Convention Center

Featured Speakers:
- Industry leaders from Google, Microsoft, Amazon
- Startup founders
- Tech innovators

Topics:
- AI & Machine Learning
- Cloud Architecture
- Cybersecurity
- Product Management

Early bird discount: 30% off until Dec 31
Register: techconf.com/summit2025

See you there!""",
            timestamp=datetime.now() - timedelta(days=4),
            labels=["conference", "invitation"],
            is_read=True
        ),
        
        # CLIENT FEEDBACK
        Email(
            id=14,
            sender="feedback@bigclient.com",
            recipients=["you@company.com"],
            subject="Feedback on Recent Project Delivery",
            body="""Hi Team,

I wanted to share some feedback on the project you delivered last week.

Positives:
✅ Delivered on time
✅ Quality exceeded expectations
✅ Great communication throughout

Areas for improvement:
⚠️ Documentation could be more detailed
⚠️ Would appreciate more frequent status updates

Overall, we're very satisfied and looking forward to the next phase!

Rating: 4.5/5

Best,
Client Success Team""",
            timestamp=datetime.now() - timedelta(days=1, hours=6),
            labels=["client", "feedback"],
            is_read=True
        ),
        
        # RECRUITMENT
        Email(
            id=15,
            sender="recruiter@techtalent.com",
            recipients=["you@company.com"],
            subject="Exciting Opportunity: Senior Engineer Role",
            body="""Hi,

I came across your profile and think you'd be a great fit for a Senior Engineer role at a fast-growing startup.

Role highlights:
- $150K - $200K salary
- Equity package
- Remote-first culture
- Cutting-edge tech stack

Company: Series B funded, 50+ employees, AI/ML focus

Interested in learning more? Let's schedule a quick call.

Best,
Tech Talent Recruiter""",
            timestamp=datetime.now() - timedelta(days=2, hours=3),
            labels=["recruitment"],
            is_read=False
        ),
        
        # EXPENSE REPORT
        Email(
            id=16,
            sender="finance@mycompany.com",
            recipients=["you@company.com"],
            subject="Expense Report Approval Required",
            body="""Hi,

Your expense report for November is pending approval.

Report ID: EXP-2024-1125
Total Amount: $1,245.67

Items:
- Client dinner: $234.50
- Conference ticket: $899.00
- Travel expenses: $112.17

Please review and approve in the finance portal by Nov 28.

Finance Team""",
            timestamp=datetime.now() - timedelta(hours=18),
            labels=["finance", "approval-required"],
            is_read=False
        ),
        
        # SECURITY NOTICE
        Email(
            id=17,
            sender="security@mycompany.com",
            recipients=["all@mycompany.com"],
            subject="🔒 Security Update: Password Policy Change",
            body="""Important Security Notice

Effective December 1, 2024, we're implementing new password requirements:

New Requirements:
- Minimum 12 characters
- Must include: uppercase, lowercase, number, special character
- Cannot reuse last 5 passwords
- Must change every 90 days

Action Required:
Update your password before Dec 1 to avoid account lockout.

Update password: security.portal.com/password

Questions? Contact security@mycompany.com

IT Security Team""",
            timestamp=datetime.now() - timedelta(days=1, hours=2),
            labels=["security", "important"],
            is_read=True
        ),
        
        # PERSONAL EMAIL
        Email(
            id=18,
            sender="friend@gmail.com",
            recipients=["you@company.com"],
            subject="Coffee next week?",
            body="""Hey!

Long time no see! Want to grab coffee next week and catch up?

I'm free Tuesday or Thursday afternoon. Let me know what works for you.

Hope you're doing well!

Cheers""",
            timestamp=datetime.now() - timedelta(hours=25),
            labels=["personal"],
            is_read=False
        ),
        
        # PRODUCT UPDATE
        Email(
            id=19,
            sender="product@mycompany.com",
            recipients=["all@mycompany.com"],
            subject="Product Update: New Features Released",
            body="""Team,

Excited to announce our latest product release!

New Features:
🎨 Redesigned dashboard
📊 Advanced analytics
🔔 Real-time notifications
🔐 Enhanced security

What's Next:
- Mobile app launch: January
- API v2: February
- Enterprise features: March

Check out the release notes: product.mycompany.com/releases

Product Team""",
            timestamp=datetime.now() - timedelta(days=2, hours=8),
            labels=["product", "announcement"],
            is_read=True
        ),
        
        # URGENT BUG REPORT
        Email(
            id=20,
            sender="qa@mycompany.com",
            recipients=["dev-team@mycompany.com"],
            subject="CRITICAL BUG: Payment Processing Failure",
            body="""URGENT - Critical Bug Report

Issue: Payment processing is failing for all transactions

Impact: HIGH - Customers cannot complete purchases
Severity: CRITICAL
Discovered: 30 minutes ago

Steps to Reproduce:
1. Add item to cart
2. Proceed to checkout
3. Enter payment details
4. Click "Pay Now"
5. Error: "Payment gateway timeout"

Error logs attached.

This needs immediate attention. All hands on deck.

QA Team""",
            timestamp=datetime.now() - timedelta(minutes=45),
            labels=["bug", "critical", "urgent"],
            is_read=False
        ),
    ]
    
    return emails


# In-memory storage
EMAILS_DB = generate_mock_emails()
DRAFTS_DB = []
draft_id_counter = 1


def get_all_emails() -> List[Email]:
    """Get all emails from mock database"""
    return EMAILS_DB


def get_email_by_id(email_id: int) -> Email:
    """Get specific email by ID"""
    for email in EMAILS_DB:
        if email.id == email_id:
            return email
    return None


def get_inbox_summary(limit: int = 10) -> str:
    """Generate inbox summary for context injection"""
    recent_emails = sorted(EMAILS_DB, key=lambda x: x.timestamp, reverse=True)[:limit]
    
    summary = f"INBOX SUMMARY (Last {limit} emails):\n\n"
    for email in recent_emails:
        summary += f"ID: {email.id}\n"
        summary += f"From: {email.sender}\n"
        summary += f"Subject: {email.subject}\n"
        summary += f"Timestamp: {email.timestamp}\n"
        summary += f"Preview: {email.body[:100]}...\n"
        summary += f"Labels: {', '.join(email.labels)}\n"
        summary += "-" * 50 + "\n"
    
    return summary


def filter_emails(
    sender: Optional[str] = None,
    category: Optional[str] = None,
    urgency: Optional[str] = None,
    is_read: Optional[bool] = None,
    labels: Optional[List[str]] = None
) -> List[Email]:
    """Filter emails based on criteria"""
    filtered = EMAILS_DB
    
    if sender:
        filtered = [e for e in filtered if sender.lower() in e.sender.lower()]
    
    if category:
        filtered = [e for e in filtered if e.category == category]
    
    if is_read is not None:
        filtered = [e for e in filtered if e.is_read == is_read]
    
    if labels:
        filtered = [e for e in filtered if any(label in e.labels for label in labels)]
    
    return filtered
