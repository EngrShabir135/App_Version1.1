import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import random
import json
import hashlib
import bcrypt
from PIL import Image
import os
import base64
from typing import Dict, List, Optional
import uuid

# Page configuration with custom theme
st.set_page_config(
    page_title="United Union Bank - AI Banking",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with United Union Bank theme (Blue & Gold)
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-blue: #1a237e;
        --secondary-blue: #283593;
        --accent-gold: #ffd700;
        --light-blue: #e8eaf6;
        --dark-blue: #0d1b36;
        --success-green: #2e7d32;
        --warning-orange: #f57c00;
        --danger-red: #c62828;
    }
    
    .main-header {
        font-size: 2.8rem;
        color: var(--primary-blue);
        font-weight: 800;
        margin-bottom: 1rem;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        background: linear-gradient(135deg, #1a237e 0%, #283593 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .sub-header {
        font-size: 1.8rem;
        color: var(--dark-blue);
        font-weight: 700;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid var(--accent-gold);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .section-header {
        font-size: 1.4rem;
        color: var(--secondary-blue);
        font-weight: 600;
        margin: 1.5rem 0 1rem 0;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .card {
        background: linear-gradient(145deg, #ffffff, #f5f7ff);
        border-radius: 20px;
        padding: 1.8rem;
        box-shadow: 0 10px 30px rgba(26, 35, 126, 0.1);
        margin-bottom: 1.5rem;
        border: 2px solid #e8eaf6;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, var(--primary-blue), var(--accent-gold));
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(26, 35, 126, 0.2);
    }
    
    .metric-card {
        background: linear-gradient(135deg, var(--primary-blue) 0%, var(--secondary-blue) 100%);
        color: white;
        border-radius: 20px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 8px 25px rgba(26, 35, 126, 0.3);
        transition: all 0.3s ease;
        border: none;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 30px rgba(26, 35, 126, 0.4);
    }
    
    .alert-card {
        background: linear-gradient(145deg, #fff3cd, #ffeaa7);
        border-left: 6px solid var(--warning-orange);
        border-radius: 15px;
        padding: 1.5rem;
        box-shadow: 0 5px 20px rgba(245, 124, 0, 0.1);
    }
    
    .success-card {
        background: linear-gradient(145deg, #d4edda, #c3e6cb);
        border-left: 6px solid var(--success-green);
        border-radius: 15px;
        padding: 1.5rem;
        box-shadow: 0 5px 20px rgba(46, 125, 50, 0.1);
    }
    
    .danger-card {
        background: linear-gradient(145deg, #f8d7da, #f5c6cb);
        border-left: 6px solid var(--danger-red);
        border-radius: 15px;
        padding: 1.5rem;
        box-shadow: 0 5px 20px rgba(198, 40, 40, 0.1);
    }
    
    .bot-message {
        background: linear-gradient(145deg, #e8eaf6, #f3f4ff);
        border-radius: 15px;
        padding: 1.2rem;
        margin: 0.8rem 0;
        border-left: 5px solid var(--secondary-blue);
        box-shadow: 0 3px 15px rgba(40, 53, 147, 0.1);
    }
    
    .human-message {
        background: linear-gradient(145deg, #bbdefb, #90caf9);
        border-radius: 15px;
        padding: 1.2rem;
        margin: 0.8rem 0;
        border-left: 5px solid var(--primary-blue);
        box-shadow: 0 3px 15px rgba(26, 35, 126, 0.1);
    }
    
    .stButton > button {
        background: linear-gradient(135deg, var(--primary-blue) 0%, var(--secondary-blue) 100%);
        color: white;
        font-weight: 600;
        border-radius: 12px;
        padding: 0.8rem 2rem;
        border: none;
        transition: all 0.3s ease;
        font-size: 1rem;
        box-shadow: 0 4px 15px rgba(26, 35, 126, 0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(26, 35, 126, 0.3);
        background: linear-gradient(135deg, var(--secondary-blue) 0%, var(--primary-blue) 100%);
    }
    
    .secondary-button {
        background: linear-gradient(135deg, #6c757d 0%, #495057 100%) !important;
    }
    
    .success-button {
        background: linear-gradient(135deg, var(--success-green) 0%, #388e3c 100%) !important;
    }
    
    .danger-button {
        background: linear-gradient(135deg, var(--danger-red) 0%, #b71c1c 100%) !important;
    }
    
    .transaction-approved {
        color: var(--success-green);
        font-weight: 700;
        padding: 4px 12px;
        background: rgba(46, 125, 50, 0.1);
        border-radius: 20px;
        display: inline-block;
    }
    
    .transaction-pending {
        color: var(--warning-orange);
        font-weight: 700;
        padding: 4px 12px;
        background: rgba(245, 124, 0, 0.1);
        border-radius: 20px;
        display: inline-block;
    }
    
    .transaction-declined {
        color: var(--danger-red);
        font-weight: 700;
        padding: 4px 12px;
        background: rgba(198, 40, 40, 0.1);
        border-radius: 20px;
        display: inline-block;
    }
    
    .status-online {
        color: var(--success-green);
        font-weight: 600;
        padding: 4px 12px;
        background: rgba(46, 125, 50, 0.1);
        border-radius: 20px;
        display: inline-block;
    }
    
    .status-offline {
        color: var(--danger-red);
        font-weight: 600;
        padding: 4px 12px;
        background: rgba(198, 40, 40, 0.1);
        border-radius: 20px;
        display: inline-block;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, var(--dark-blue) 0%, var(--primary-blue) 100%);
    }
    
    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e8eaf6;
        padding: 12px;
        font-size: 1rem;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: var(--primary-blue);
        box-shadow: 0 0 0 3px rgba(26, 35, 126, 0.1);
    }
    
    .stSelectbox > div > div > div {
        border-radius: 12px;
        border: 2px solid #e8eaf6;
    }
    
    .stDateInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e8eaf6;
    }
    
    /* Logo styling */
    .logo-container {
        text-align: center;
        padding: 1rem 0;
        margin-bottom: 2rem;
    }
    
    .bank-logo {
        max-width: 250px;
        margin: 0 auto;
        display: block;
    }
    
    /* Animation for loading */
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    
    .pulse {
        animation: pulse 2s infinite;
    }
    
    /* Badge styling */
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        margin: 2px;
    }
    
    .badge-primary {
        background: linear-gradient(135deg, var(--primary-blue) 0%, var(--secondary-blue) 100%);
        color: white;
    }
    
    .badge-success {
        background: linear-gradient(135deg, var(--success-green) 0%, #388e3c 100%);
        color: white;
    }
    
    .badge-warning {
        background: linear-gradient(135deg, var(--warning-orange) 0%, #ef6c00 100%);
        color: white;
    }
    
    .badge-danger {
        background: linear-gradient(135deg, var(--danger-red) 0%, #b71c1c 100%);
        color: white;
    }
    
    /* Progress bars */
    .progress-bar {
        height: 12px;
        background: #e8eaf6;
        border-radius: 10px;
        overflow: hidden;
        margin: 10px 0;
    }
    
    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, var(--primary-blue), var(--accent-gold));
        border-radius: 10px;
        transition: width 0.5s ease;
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2rem;
        }
        .sub-header {
            font-size: 1.4rem;
        }
    }
</style>
""", unsafe_allow_html=True)

class AuthenticationSystem:
    """Handles user authentication"""
    
    def __init__(self):
        self.users_file = "users.json"
        self.load_users()
    
    def load_users(self):
        """Load users from file"""
        if os.path.exists(self.users_file):
            with open(self.users_file, 'r') as f:
                self.users = json.load(f)
        else:
            self.users = {}
    
    def save_users(self):
        """Save users to file"""
        with open(self.users_file, 'w') as f:
            json.dump(self.users, f, indent=2)
    
    def hash_password(self, password):
        """Hash password using bcrypt"""
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode(), salt)
        return hashed.decode()
    
    def verify_password(self, password, hashed):
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode(), hashed.encode())
    
    def register(self, username, password, email, full_name):
        """Register a new user"""
        if username in self.users:
            return False, "Username already exists"
        
        hashed_password = self.hash_password(password)
        self.users[username] = {
            'password': hashed_password,
            'email': email,
            'full_name': full_name,
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'last_login': None,
            'account_number': f"UUB{random.randint(10000000, 99999999)}",
            'balance': 10000.00  # Initial balance for demo
        }
        self.save_users()
        return True, "Registration successful!"
    
    def login(self, username, password):
        """Login user"""
        if username not in self.users:
            return False, "Invalid username or password"
        
        if not self.verify_password(password, self.users[username]['password']):
            return False, "Invalid username or password"
        
        self.users[username]['last_login'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.save_users()
        return True, "Login successful!"

class AIBotSystem:
    """Simulated AI Bot System for Banking"""
    
    def __init__(self, username):
        self.username = username
        self.bots = {
            'ceo': {"name": "🤖 CEO Bot", "status": "online", "color": "#1a237e"},
            'security': {"name": "🔒 Security Bot", "status": "online", "color": "#c62828"},
            'operations': {"name": "⚙️ Operations Bot", "status": "online", "color": "#2e7d32"},
            'customer_service': {"name": "💬 Customer Service Bot", "status": "online", "color": "#283593"},
            'finance': {"name": "💰 Finance Bot", "status": "online", "color": "#f57c00"},
            'marketing': {"name": "📈 Marketing Bot", "status": "online", "color": "#6a1b9a"}
        }
        self.transaction_history = []
        self.alerts = []
        self.customer_data = {}
        self.initialize_data()
    
    def initialize_data(self):
        """Initialize sample data"""
        # Sample customer accounts
        self.customer_data = {
            'accounts': [
                {'id': 1, 'type': 'Premium Checking', 'balance': 25432.67, 'number': '****4832', 'interest': 0.5},
                {'id': 2, 'type': 'High-Yield Savings', 'balance': 78945.14, 'number': '****7916', 'interest': 2.5},
                {'id': 3, 'type': 'Wealth Investment', 'balance': 152345.89, 'number': '****6254', 'interest': 8.2}
            ],
            'cards': [
                {'id': 1, 'type': 'Visa Infinite', 'number': '**** **** **** 4321', 'limit': 25000, 'used': 8345.67, 'color': '#1a237e'},
                {'id': 2, 'type': 'Mastercard World Elite', 'number': '**** **** **** 8765', 'limit': 50000, 'used': 15678.90, 'color': '#283593'}
            ],
            'loans': [
                {'id': 1, 'type': 'Smart Mortgage', 'amount': 450000, 'remaining': 287500, 'rate': 3.2, 'due': '2045-12-01'},
                {'id': 2, 'type': 'AutoFlex Loan', 'amount': 55000, 'remaining': 21200, 'rate': 3.8, 'due': '2027-06-01'}
            ],
            'investments': [
                {'name': 'Tech Growth Fund', 'value': 45230, 'change': '+12.5%', 'color': '#2e7d32'},
                {'name': 'Global Bond Fund', 'value': 32150, 'change': '+3.2%', 'color': '#1a237e'},
                {'name': 'Sustainable Energy', 'value': 28940, 'change': '+8.7%', 'color': '#388e3c'},
                {'name': 'AI Innovation ETF', 'value': 18750, 'change': '+25.3%', 'color': '#6a1b9a'}
            ]
        }
        
        # Generate sample transactions
        merchants = ['Amazon Prime', 'Starbucks Reserve', 'Apple Store', 'Whole Foods', 'Netflix', 'Uber Premium', 'Spotify', 'Costco Business']
        categories = ['Shopping', 'Food & Dining', 'Entertainment', 'Transportation', 'Bills & Utilities', 'Healthcare', 'Travel']
        
        for i in range(30):
            date = datetime.now() - timedelta(days=random.randint(0, 90))
            amount = round(random.uniform(15, 1500), 2)
            category = random.choice(categories)
            
            self.transaction_history.append({
                'id': i + 1,
                'date': date.strftime('%Y-%m-%d'),
                'time': date.strftime('%H:%M'),
                'description': random.choice(merchants),
                'category': category,
                'amount': amount if random.random() > 0.3 else -amount,
                'status': random.choice(['Completed', 'Pending', 'Declined']),
                'fraud_risk': round(random.uniform(0, 0.25), 3),
                'ai_reviewed': random.choice([True, False]),
                'location': random.choice(['New York, NY', 'San Francisco, CA', 'Online', 'London, UK', 'Tokyo, JP'])
            })
        
        # Sort by date
        self.transaction_history.sort(key=lambda x: x['date'], reverse=True)
    
    def ceo_bot_analysis(self):
        """CEO Bot provides strategic insights"""
        total_balance = sum(acc['balance'] for acc in self.customer_data['accounts'])
        total_investments = sum(inv['value'] for inv in self.customer_data['investments'])
        total_loans = sum(loan['remaining'] for loan in self.customer_data['loans'])
        
        insights = [
            f"🏦 **Total Assets**: **${total_balance + total_investments:,.2f}** | Net Worth Growth: **+2.8% this month**",
            f"📊 **AI Portfolio Performance**: **+8.4% YTD** vs Market Average 5.2%",
            f"🎯 **Strategic Focus**: AI-driven personalized wealth management",
            f"🛡️ **Security Status**: All systems secure, **99.99% uptime**",
            f"📋 **Regulatory Compliance**: **100% compliance score** this quarter",
            f"💡 **Recommendation**: Consider increasing tech fund allocation by 5%"
        ]
        return insights
    
    def security_bot_check(self, transaction):
        """Security Bot analyzes transaction for fraud"""
        risk_factors = []
        risk_score = 0.0
        
        if transaction['amount'] > 5000:
            risk_factors.append("High amount transaction")
            risk_score += 0.3
        
        if transaction.get('location', '') == 'International':
            risk_factors.append("International transaction")
            risk_score += 0.2
        
        if 'Cryptocurrency' in transaction.get('merchant', ''):
            risk_factors.append("Crypto-related merchant")
            risk_score += 0.4
        
        if 'New Merchant' in transaction.get('type', ''):
            risk_factors.append("First time with merchant")
            risk_score += 0.15
        
        # Add some randomness
        risk_score = min(0.95, risk_score + random.uniform(0, 0.15))
        
        if risk_score > 0.7:
            decision = "🔴 DECLINED - High fraud risk detected"
            action = "Transaction blocked, customer notified"
            color = "#c62828"
        elif risk_score > 0.4:
            decision = "🟡 FLAGGED - Requires verification"
            action = "Request 2FA, hold for 24h review"
            color = "#f57c00"
        else:
            decision = "🟢 APPROVED - Low risk transaction"
            action = "Processed immediately"
            color = "#2e7d32"
        
        return {
            'risk_score': risk_score,
            'decision': decision,
            'action': action,
            'factors': risk_factors,
            'color': color
        }
    
    def operations_bot_process(self, transaction_type, details):
        """Operations Bot processes banking operations"""
        responses = {
            'transfer': f"✅ **Transfer Initiated**: ${details.get('amount', 0):,.2f} to {details.get('recipient', 'account')}\n📅 Estimated completion: 1 business day",
            'payment': f"✅ **Bill Payment Scheduled**: ${details.get('amount', 0):,.2f} to {details.get('payee', 'payee')}\n⏰ Payment date: {details.get('date', 'Tomorrow')}",
            'loan_application': f"✅ **Loan Application Received**: ${details.get('amount', 0):,.2f}\n🤖 AI review in progress. Decision in 24h",
            'account_open': f"✅ **New Account Application Received**\n📋 KYC verification initiated",
            'card_request': f"✅ **New Card Requested**: {details.get('type', 'Credit Card')}\n📬 Delivery in 5-7 business days"
        }
        return responses.get(transaction_type, "Operation received by AI system")
    
    def customer_service_bot(self, query):
        """Customer Service Bot responds to queries"""
        responses = {
            'balance': f"**Your total balance across all accounts is $257,723.70**\n💡 *Tip: Our AI recommends moving 15% to high-yield savings*",
            'transaction': f"**Here are your recent transactions:**\n• Amazon Prime: $129.99 (Today)\n• Starbucks: $8.75 (Yesterday)\n• Netflix: $15.99 (3 days ago)\n🔍 *Security Bot reviewed all transactions*",
            'loan': f"**Based on your excellent profile:**\n✅ Pre-approved for personal loan up to **$50,000** at **4.9% APR**\n💰 Instant approval available",
            'fraud': f"**Security Status:** All clear! 🛡️\nNo suspicious activity detected in last 30 days\n⏰ Last security scan: Just now",
            'card': f"**Card Analysis:** Spending patterns normal\n💳 Available credit: **$41,475.43**\n📈 Recommendation: Consider premium card upgrade",
            'investment': f"**AI Investment Recommendation:**\n📊 Current allocation optimal\n🎯 Suggested: Add 5% to AI Innovation ETF\n📈 Projected return: +12-15% annually",
            'help': f"**I can help you with:**\n• Account balances & transactions\n• Loan applications & rates\n• Investment recommendations\n• Fraud detection & security\n• Card services & upgrades\n\nJust ask me anything! 🤖",
            'hi': f"**Hello! I'm your AI Banking Assistant** 🏦\nHow can I help you today? You can ask about:\n• Your account balance\n• Recent transactions\n• Loan options\n• Investment advice\n• Security checks"
        }
        
        query_lower = query.lower()
        for key in responses:
            if key in query_lower:
                return f"💬 **AI Banking Assistant**: {responses[key]}"
        
        return f"💬 **AI Banking Assistant**: I understand you're asking about '{query}'. For detailed assistance, please specify if this is about:\n• Account balances\n• Transactions\n• Loans\n• Investments\n• Security\nOr type 'help' for all options!"

class BankingDashboard:
    """Main Banking Dashboard"""
    
    def __init__(self):
        self.auth = AuthenticationSystem()
        self.ai_system = None
        self.initialize_session_state()
    
    def initialize_session_state(self):
        """Initialize session state variables"""
        if 'authenticated' not in st.session_state:
            st.session_state.authenticated = False
        if 'username' not in st.session_state:
            st.session_state.username = None
        if 'page' not in st.session_state:
            st.session_state.page = 'dashboard'
        if 'chat_history' not in st.session_state:
            st.session_state.chat_history = []
        if 'show_welcome' not in st.session_state:
            st.session_state.show_welcome = True
    
    def load_logo(self):
        """Load and display bank logo"""
        try:
            logo = Image.open("logo.jpeg")
            st.image(logo, width=200)
        except:
            # Create a stylized logo if file not found
            st.markdown("""
            <div style="text-align: center; padding: 20px;">
                <div style="font-size: 2.5rem; font-weight: 800; color: #1a237e; margin-bottom: 10px;">
                    🏦 UNITED UNION BANK
                </div>
                <div style="font-size: 1rem; color: #666; letter-spacing: 3px;">
                    AI-POWERED BANKING
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    def render_auth_pages(self):
        """Render authentication pages (login/signup)"""
        
        # Welcome animation
        if st.session_state.show_welcome:
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                st.markdown("""
                <div style="text-align: center; padding: 40px 20px; background: linear-gradient(135deg, #1a237e 0%, #283593 100%); 
                         border-radius: 20px; color: white; margin: 50px 0;">
                    <div style="font-size: 3rem; margin-bottom: 20px;">🏦</div>
                    <h1 style="font-size: 2.5rem; margin-bottom: 10px;">Welcome to</h1>
                    <h2 style="font-size: 3rem; font-weight: 800; margin-bottom: 20px; color: #ffd700;">
                        UNITED UNION BANK
                    </h2>
                    <p style="font-size: 1.2rem; opacity: 0.9;">The Future of AI-Powered Banking</p>
                    <div style="margin-top: 30px;">
                        <button onclick="window.location.reload()" style="background: #ffd700; color: #1a237e; border: none; 
                                padding: 15px 40px; font-size: 1.2rem; font-weight: 600; border-radius: 25px; cursor: pointer;">
                            Get Started →
                        </button>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            if st.button("Continue to Banking", key="continue_btn"):
                st.session_state.show_welcome = False
                st.rerun()
            return
        
        # Main auth interface
        tab1, tab2 = st.tabs(["🔐 Login", "📝 Sign Up"])
        
        with tab1:
            st.markdown("""
            <div style="text-align: center; margin-bottom: 30px;">
                <h2 style="color: #1a237e;">Welcome Back to United Union Bank</h2>
                <p style="color: #666;">Secure AI-Powered Banking Experience</p>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                with st.form("login_form"):
                    username = st.text_input("Username", placeholder="Enter your username")
                    password = st.text_input("Password", type="password", placeholder="Enter your password")
                    
                    col_a, col_b = st.columns(2)
                    with col_a:
                        login_btn = st.form_submit_button("🔐 Login", use_container_width=True)
                    with col_b:
                        forgot_btn = st.form_submit_button("🔓 Forgot Password?", use_container_width=True)
                    
                    if login_btn and username and password:
                        success, message = self.auth.login(username, password)
                        if success:
                            st.session_state.authenticated = True
                            st.session_state.username = username
                            self.ai_system = AIBotSystem(username)
                            st.success(f"✅ {message}")
                            time.sleep(1)
                            st.rerun()
                        else:
                            st.error(f"❌ {message}")
                    
                    if forgot_btn:
                        st.info("Password reset link sent to registered email")
        
        with tab2:
            st.markdown("""
            <div style="text-align: center; margin-bottom: 30px;">
                <h2 style="color: #1a237e;">Join United Union Bank</h2>
                <p style="color: #666;">Experience the future of banking today</p>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                with st.form("signup_form"):
                    full_name = st.text_input("Full Name", placeholder="John Smith")
                    email = st.text_input("Email Address", placeholder="john@example.com")
                    username = st.text_input("Choose Username", placeholder="johnsmith")
                    password = st.text_input("Create Password", type="password", placeholder="Minimum 8 characters")
                    confirm_password = st.text_input("Confirm Password", type="password")
                    
                    agree = st.checkbox("I agree to the Terms & Conditions and Privacy Policy")
                    
                    if st.form_submit_button("🚀 Create Account", use_container_width=True):
                        if not all([full_name, email, username, password, confirm_password]):
                            st.error("Please fill all fields")
                        elif password != confirm_password:
                            st.error("Passwords don't match")
                        elif len(password) < 8:
                            st.error("Password must be at least 8 characters")
                        elif not agree:
                            st.error("Please agree to Terms & Conditions")
                        else:
                            success, message = self.auth.register(username, password, email, full_name)
                            if success:
                                st.success(f"✅ {message}")
                                time.sleep(2)
                                st.session_state.authenticated = True
                                st.session_state.username = username
                                self.ai_system = AIBotSystem(username)
                                st.rerun()
                            else:
                                st.error(f"❌ {message}")
    
    def render_sidebar(self):
        """Render sidebar navigation"""
        with st.sidebar:
            # Logo
            self.load_logo()
            st.markdown("---")
            
            # User info
            if st.session_state.authenticated:
                user_info = self.auth.users[st.session_state.username]
                st.markdown(f"""
                <div style="text-align: center; padding: 15px; background: linear-gradient(135deg, #283593, #1a237e); 
                         border-radius: 15px; color: white; margin-bottom: 20px;">
                    <div style="font-size: 2rem; margin-bottom: 10px;">👤</div>
                    <h3 style="margin: 0;">{user_info['full_name']}</h3>
                    <p style="margin: 5px 0; font-size: 0.9em; opacity: 0.8;">Account: {user_info['account_number']}</p>
                    <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 10px; display: inline-block;">
                        💰 ${user_info['balance']:,.2f}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            # Navigation
            st.markdown("### 🧭 Navigation")
            
            nav_options = [
                ("📊 Dashboard", "dashboard"),
                ("💳 Accounts", "accounts"),
                ("🔄 Transactions", "transactions"),
                ("🤖 AI Bots", "ai_bots"),
                ("📈 Investments", "investments"),
                ("🛡️ Security", "security"),
                ("⚙️ Settings", "settings")
            ]
            
            for icon_text, page in nav_options:
                if st.button(f"{icon_text}", key=f"nav_{page}", use_container_width=True):
                    st.session_state.page = page
            
            st.markdown("---")
            
            # Quick Actions
            st.markdown("### ⚡ Quick Actions")
            quick_col1, quick_col2 = st.columns(2)
            with quick_col1:
                if st.button("💰 Transfer", use_container_width=True):
                    st.session_state.quick_action = 'transfer'
            with quick_col2:
                if st.button("📄 Statement", use_container_width=True):
                    st.session_state.quick_action = 'statement'
            
            quick_col3, quick_col4 = st.columns(2)
            with quick_col3:
                if st.button("💳 Card", use_container_width=True):
                    st.session_state.quick_action = 'card'
            with quick_col4:
                if st.button("📊 Invest", use_container_width=True):
                    st.session_state.quick_action = 'invest'
            
            st.markdown("---")
            
            # AI System Status
            st.markdown("### 🤖 AI System Status")
            status_html = """
            <div style="background: linear-gradient(135deg, #2e7d32, #388e3c); 
                     color: white; padding: 10px; border-radius: 10px; text-align: center;">
                <div style="font-size: 1.2rem; font-weight: 600;">ALL SYSTEMS OPERATIONAL</div>
                <div style="font-size: 0.8rem; opacity: 0.9;">99.99% Uptime</div>
            </div>
            """
            st.markdown(status_html, unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Logout button
            if st.button("🚪 Logout", use_container_width=True):
                st.session_state.authenticated = False
                st.session_state.username = None
                st.rerun()
    
    def render_dashboard(self):
        """Render main dashboard"""
        st.markdown('<div class="main-header">AI-Powered Banking Dashboard</div>', unsafe_allow_html=True)
        
        # Welcome message
        user_info = self.auth.users[st.session_state.username]
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #e8eaf6, #f3f4ff); padding: 20px; border-radius: 15px; margin-bottom: 30px;">
            <h3 style="margin: 0; color: #1a237e;">Welcome back, {user_info['full_name']}! 👋</h3>
            <p style="margin: 5px 0 0 0; color: #666;">Here's your financial overview for {datetime.now().strftime('%B %d, %Y')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Top Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_balance = sum(acc['balance'] for acc in self.ai_system.customer_data['accounts'])
            st.markdown(f'''
            <div class="metric-card">
                <div style="font-size: 2rem; margin-bottom: 10px;">💰</div>
                <h3 style="margin: 0; font-size: 1rem; opacity: 0.9;">Total Balance</h3>
                <h2 style="margin: 10px 0; font-size: 1.8rem;">${total_balance:,.2f}</h2>
                <p style="margin: 0; font-size: 0.9rem;">↑ 2.4% this month</p>
            </div>
            ''', unsafe_allow_html=True)
        
        with col2:
            total_invested = sum(inv['value'] for inv in self.ai_system.customer_data['investments'])
            st.markdown(f'''
            <div class="metric-card">
                <div style="font-size: 2rem; margin-bottom: 10px;">📈</div>
                <h3 style="margin: 0; font-size: 1rem; opacity: 0.9;">Investments</h3>
                <h2 style="margin: 10px 0; font-size: 1.8rem;">${total_invested:,.2f}</h2>
                <p style="margin: 0; font-size: 0.9rem;">↑ 5.7% YTD</p>
            </div>
            ''', unsafe_allow_html=True)
        
        with col3:
            credit_used = sum(card['used'] for card in self.ai_system.customer_data['cards'])
            credit_limit = sum(card['limit'] for card in self.ai_system.customer_data['cards'])
            utilization = (credit_used / credit_limit) * 100
            st.markdown(f'''
            <div class="metric-card">
                <div style="font-size: 2rem; margin-bottom: 10px;">💳</div>
                <h3 style="margin: 0; font-size: 1rem; opacity: 0.9;">Credit Available</h3>
                <h2 style="margin: 10px 0; font-size: 1.8rem;">${credit_limit - credit_used:,.0f}</h2>
                <p style="margin: 0; font-size: 0.9rem;">{utilization:.1f}% utilized</p>
            </div>
            ''', unsafe_allow_html=True)
        
        with col4:
            loan_balance = sum(loan['remaining'] for loan in self.ai_system.customer_data['loans'])
            st.markdown(f'''
            <div class="metric-card">
                <div style="font-size: 2rem; margin-bottom: 10px;">🏦</div>
                <h3 style="margin: 0; font-size: 1rem; opacity: 0.9;">Loan Balance</h3>
                <h2 style="margin: 10px 0; font-size: 1.8rem;">${loan_balance:,.2f}</h2>
                <p style="margin: 0; font-size: 0.9rem;">↓ 3.2% this quarter</p>
            </div>
            ''', unsafe_allow_html=True)
        
        # Two column layout
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Recent Transactions
            st.markdown('<div class="sub-header">Recent Transactions</div>', unsafe_allow_html=True)
            recent_transactions = self.ai_system.transaction_history[:8]
            
            for tx in recent_transactions:
                status_class = {
                    'Completed': 'transaction-approved',
                    'Pending': 'transaction-pending',
                    'Declined': 'transaction-declined'
                }.get(tx['status'], '')
                
                amount_color = "#2e7d32" if tx['amount'] > 0 else "#c62828"
                amount_prefix = "+" if tx['amount'] > 0 else ""
                
                st.markdown(f'''
                <div class="card">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div style="flex: 1;">
                            <div style="display: flex; align-items: center; gap: 10px;">
                                <div style="width: 40px; height: 40px; background: linear-gradient(135deg, #1a237e, #283593); 
                                         border-radius: 10px; display: flex; align-items: center; justify-content: center; color: white;">
                                    {tx['description'][0]}
                                </div>
                                <div>
                                    <strong style="font-size: 1.1rem;">{tx['description']}</strong><br>
                                    <small>{tx['date']} • {tx['time']} • {tx['category']}</small><br>
                                    <small style="color: #666;">{tx['location']}</small>
                                </div>
                            </div>
                        </div>
                        <div style="text-align: right;">
                            <div style="font-size: 1.2rem; font-weight: 700; color: {amount_color};">
                                {amount_prefix}${abs(tx['amount']):,.2f}
                            </div>
                            <div class="{status_class}">{tx['status']}</div>
                            <small>Risk: {tx['fraud_risk']*100:.1f}%</small>
                        </div>
                    </div>
                </div>
                ''', unsafe_allow_html=True)
            
            # View all transactions button
            if st.button("View All Transactions →", use_container_width=True):
                st.session_state.page = 'transactions'
        
        with col2:
            # AI Bot Activity
            st.markdown('<div class="sub-header">🤖 AI Bot Activity</div>', unsafe_allow_html=True)
            
            bot_activities = [
                {"bot": "🤖 CEO Bot", "activity": "Analyzing Q3 investment strategy", "time": "5 min ago", "color": "#1a237e"},
                {"bot": "🔒 Security Bot", "activity": "Prevented 3 fraud attempts", "time": "15 min ago", "color": "#c62828"},
                {"bot": "⚙️ Operations Bot", "activity": "Processed 1,247 transactions", "time": "1 hour ago", "color": "#2e7d32"},
                {"bot": "💰 Finance Bot", "activity": "Updated investment forecasts", "time": "2 hours ago", "color": "#f57c00"},
                {"bot": "💬 Customer Bot", "activity": "Resolved 89 customer queries", "time": "3 hours ago", "color": "#283593"}
            ]
            
            for activity in bot_activities:
                st.markdown(f'''
                <div class="bot-message">
                    <div style="display: flex; align-items: start; gap: 10px;">
                        <div style="font-size: 1.5rem;">{activity['bot'].split()[0]}</div>
                        <div style="flex: 1;">
                            <strong style="color: {activity['color']};">{activity['bot'].split()[1]}</strong><br>
                            <small>{activity['activity']}</small><br>
                            <small style="color: #666; font-size: 0.8rem;">{activity['time']}</small>
                        </div>
                    </div>
                </div>
                ''', unsafe_allow_html=True)
            
            # Quick Transfer
            st.markdown('<div class="sub-header">Quick Transfer</div>', unsafe_allow_html=True)
            with st.form("transfer_form"):
                amount = st.number_input("Amount", min_value=1.0, max_value=10000.0, value=500.0, step=50.0)
                recipient = st.selectbox("To Account", ["Savings Account", "Investment Account", "External Bank", "Credit Card Payment"])
                purpose = st.text_input("Purpose/Note")
                
                if st.form_submit_button("🚀 Make Transfer", use_container_width=True):
                    result = self.ai_system.operations_bot_process('transfer', {
                        'amount': amount,
                        'recipient': recipient
                    })
                    st.success(result)
            
            # Security Alerts
            st.markdown('<div class="sub-header">🔒 Security Alerts</div>', unsafe_allow_html=True)
            st.markdown('''
            <div class="success-card">
                <strong>✅ All Systems Secure</strong><br>
                <small>No security alerts in last 24 hours</small>
            </div>
            ''', unsafe_allow_html=True)
    
    def render_accounts_page(self):
        """Render accounts management page"""
        st.markdown('<div class="main-header">💳 Account Management</div>', unsafe_allow_html=True)
        
        # Account Cards
        st.markdown('<div class="sub-header">Your Accounts</div>', unsafe_allow_html=True)
        cols = st.columns(3)
        
        for idx, account in enumerate(self.ai_system.customer_data['accounts']):
            with cols[idx % 3]:
                interest_emoji = "💰" if account['interest'] > 2 else "💵"
                st.markdown(f'''
                <div class="card">
                    <div style="display: flex; justify-content: space-between; align-items: start;">
                        <div>
                            <h3 style="margin: 0; color: #1a237e;">{account['type']}</h3>
                            <p style="margin: 5px 0; font-size: 0.9rem; color: #666;">Account: {account['number']}</p>
                        </div>
                        <div style="font-size: 2rem;">{interest_emoji}</div>
                    </div>
                    <h2 style="margin: 15px 0; color: #1a237e; font-size: 2rem;">${account['balance']:,.2f}</h2>
                    <div style="background: rgba(26, 35, 126, 0.1); padding: 8px 12px; border-radius: 10px; margin: 10px 0;">
                        <small>Interest Rate: <strong>{account['interest']}% APY</strong></small>
                    </div>
                    <div style="display: flex; gap: 10px; margin-top: 15px;">
                        <button style="background: linear-gradient(135deg, #1a237e, #283593); color: white; border: none; 
                                padding: 10px 15px; border-radius: 10px; flex: 1; cursor: pointer;">
                            Deposit
                        </button>
                        <button style="background: linear-gradient(135deg, #6c757d, #495057); color: white; border: none; 
                                padding: 10px 15px; border-radius: 10px; flex: 1; cursor: pointer;">
                            Withdraw
                        </button>
                    </div>
                </div>
                ''', unsafe_allow_html=True)
        
        # Credit Cards
        st.markdown('<div class="sub-header">💳 Credit Cards</div>', unsafe_allow_html=True)
        card_cols = st.columns(2)
        
        for idx, card in enumerate(self.ai_system.customer_data['cards']):
            with card_cols[idx % 2]:
                utilization = (card['used'] / card['limit']) * 100
                progress_color = "#c62828" if utilization > 80 else "#f57c00" if utilization > 50 else "#2e7d32"
                
                st.markdown(f'''
                <div class="card" style="border-left-color: {card['color']};">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <h3 style="margin: 0; color: {card['color']};">{card['type']}</h3>
                            <h4 style="margin: 5px 0; letter-spacing: 2px;">{card['number']}</h4>
                        </div>
                        <div style="font-size: 2rem;">💳</div>
                    </div>
                    <div style="margin: 15px 0;">
                        <div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
                            <span>Credit Limit:</span>
                            <strong>${card['limit']:,.2f}</strong>
                        </div>
                        <div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
                            <span>Used:</span>
                            <strong>${card['used']:,.2f}</strong>
                        </div>
                        <div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
                            <span>Available:</span>
                            <strong style="color: #2e7d32;">${card['limit'] - card['used']:,.2f}</strong>
                        </div>
                    </div>
                    <div style="margin: 20px 0;">
                        <div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
                            <span>Utilization:</span>
                            <strong>{utilization:.1f}%</strong>
                        </div>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: {utilization}%; background: linear-gradient(90deg, {progress_color}, {card['color']});"></div>
                        </div>
                    </div>
                    <button style="background: linear-gradient(135deg, #c62828, #b71c1c); color: white; border: none; 
                            padding: 12px; border-radius: 10px; width: 100%; cursor: pointer; font-weight: 600;">
                        🔒 Freeze Card
                    </button>
                </div>
                ''', unsafe_allow_html=True)
        
        # Loans
        st.markdown('<div class="sub-header">🏦 Active Loans</div>', unsafe_allow_html=True)
        for loan in self.ai_system.customer_data['loans']:
            progress = ((loan['amount'] - loan['remaining']) / loan['amount']) * 100
            progress_color = "#2e7d32" if progress > 50 else "#f57c00"
            
            st.markdown(f'''
            <div class="card">
                <div style="display: flex; justify-content: space-between;">
                    <div style="flex: 1;">
                        <h3 style="margin: 0; color: #1a237e;">{loan['type']}</h3>
                        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 15px;">
                            <div>
                                <small style="color: #666;">Original Amount</small>
                                <div style="font-weight: 600; font-size: 1.1rem;">${loan['amount']:,.2f}</div>
                            </div>
                            <div>
                                <small style="color: #666;">Remaining Balance</small>
                                <div style="font-weight: 600; font-size: 1.1rem; color: #c62828;">${loan['remaining']:,.2f}</div>
                            </div>
                            <div>
                                <small style="color: #666;">Interest Rate</small>
                                <div style="font-weight: 600; font-size: 1.1rem;">{loan['rate']}% APR</div>
                            </div>
                            <div>
                                <small style="color: #666;">Due Date</small>
                                <div style="font-weight: 600; font-size: 1.1rem;">{loan['due']}</div>
                            </div>
                        </div>
                    </div>
                    <div style="text-align: right; padding-left: 20px;">
                        <div style="font-size: 2rem; color: #1a237e; margin-bottom: 10px;">📋</div>
                        <h2 style="color: {progress_color}; margin: 0;">{progress:.1f}% Paid</h2>
                        <small>AI Recommendation: {'✅ Keep current plan' if loan['rate'] < 4 else '🔄 Consider refinancing'}</small>
                    </div>
                </div>
                <div style="margin: 20px 0;">
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {progress}%; background: linear-gradient(90deg, {progress_color}, #1a237e);"></div>
                    </div>
                </div>
                <button style="background: linear-gradient(135deg, #1a237e, #283593); color: white; border: none; 
                        padding: 12px; border-radius: 10px; width: 100%; cursor: pointer; font-weight: 600;">
                    💰 Make Extra Payment
                </button>
            </div>
            ''', unsafe_allow_html=True)
    
    def render_transactions_page(self):
        """Render transactions page"""
        st.markdown('<div class="main-header">🔄 Transaction History</div>', unsafe_allow_html=True)
        
        # Filters
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            start_date = st.date_input("Start Date", datetime.now() - timedelta(days=30))
        with col2:
            end_date = st.date_input("End Date", datetime.now())
        with col3:
            categories = st.multiselect("Categories", ['All', 'Shopping', 'Food & Dining', 'Entertainment', 'Transportation', 'Bills & Utilities'])
        with col4:
            min_amount = st.number_input("Min Amount", value=0.0)
            max_amount = st.number_input("Max Amount", value=10000.0)
        
        # Transaction Table
        st.markdown('<div class="sub-header">Transaction Details</div>', unsafe_allow_html=True)
        
        df = pd.DataFrame(self.ai_system.transaction_history)
        
        # Enhanced dataframe display
        st.dataframe(
            df.style.format({
                'amount': '${:,.2f}',
                'fraud_risk': '{:.1%}'
            }).apply(
                lambda x: ['background: linear-gradient(90deg, rgba(213, 245, 227, 0.3), rgba(213, 245, 227, 0.1))' if x.status == 'Completed' else 
                          'background: linear-gradient(90deg, rgba(255, 243, 205, 0.3), rgba(255, 243, 205, 0.1))' if x.status == 'Pending' else
                          'background: linear-gradient(90deg, rgba(248, 215, 218, 0.3), rgba(248, 215, 218, 0.1))' for _ in x],
                axis=1
            ).apply(
                lambda x: ['color: #2e7d32' if x.amount > 0 else 'color: #c62828' for _ in x],
                axis=0
            ),
            use_container_width=True,
            height=400,
            column_config={
                "date": "Date",
                "time": "Time",
                "description": "Description",
                "category": "Category",
                "amount": "Amount",
                "status": "Status",
                "fraud_risk": "Risk Score",
                "location": "Location"
            }
        )
        
        # Transaction Analysis
        st.markdown('<div class="sub-header">📊 AI Transaction Analysis</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Spending by Category
            category_data = df.groupby('category')['amount'].sum().abs().reset_index()
            fig1 = px.pie(category_data, values='amount', names='category', 
                         title='Spending by Category',
                         color_discrete_sequence=px.colors.sequential.Blues_r)
            fig1.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            # Fraud Risk Distribution
            fig2 = px.histogram(df, x='fraud_risk', nbins=20, 
                               title='Fraud Risk Distribution',
                               color_discrete_sequence=['#1a237e'])
            fig2.update_layout(xaxis_title="Fraud Risk Score", 
                             yaxis_title="Number of Transactions",
                             bargap=0.1)
            st.plotly_chart(fig2, use_container_width=True)
        
        # AI Fraud Detection Test
        st.markdown('<div class="sub-header">🔍 Test AI Fraud Detection</div>', unsafe_allow_html=True)
        
        test_col1, test_col2, test_col3 = st.columns(3)
        
        with test_col1:
            test_amount = st.number_input("Transaction Amount", value=2500.0, step=100.0)
        with test_col2:
            test_merchant = st.selectbox("Merchant Type", ["International Wire Transfer", "Cryptocurrency Exchange", "New Online Merchant", "High-End Retail"])
        with test_col3:
            test_location = st.selectbox("Location", ["Domestic", "International High-Risk", "Online"])
        
        if st.button("🤖 Analyze with Security Bot", use_container_width=True):
            test_transaction = {
                'amount': test_amount,
                'merchant': test_merchant,
                'location': test_location,
                'category': 'Test Transaction'
            }
            
            with st.spinner("Security Bot analyzing transaction..."):
                time.sleep(1)
                result = self.ai_system.security_bot_check(test_transaction)
                
                # Display result in a card
                risk_color = result['color']
                st.markdown(f'''
                <div class="card" style="border-left-color: {risk_color};">
                    <div style="text-align: center; margin-bottom: 20px;">
                        <div style="font-size: 3rem; margin-bottom: 10px;">{"🔒" if risk_color == "#c62828" else "⚠️" if risk_color == "#f57c00" else "✅"}</div>
                        <h2 style="color: {risk_color}; margin: 0;">{result['decision']}</h2>
                    </div>
                    
                    <div style="background: rgba(26, 35, 126, 0.1); padding: 20px; border-radius: 10px; margin: 20px 0;">
                        <h3 style="margin: 0 0 10px 0; color: #1a237e;">Analysis Details</h3>
                        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 15px;">
                            <div>
                                <small style="color: #666;">Transaction Amount</small>
                                <div style="font-weight: 600; font-size: 1.2rem;">${test_amount:,.2f}</div>
                            </div>
                            <div>
                                <small style="color: #666;">Risk Score</small>
                                <div style="font-weight: 600; font-size: 1.2rem; color: {risk_color};">{result['risk_score']:.1%}</div>
                            </div>
                            <div>
                                <small style="color: #666;">Merchant Type</small>
                                <div style="font-weight: 600;">{test_merchant}</div>
                            </div>
                            <div>
                                <small style="color: #666;">Location</small>
                                <div style="font-weight: 600;">{test_location}</div>
                            </div>
                        </div>
                    </div>
                    
                    <div style="margin: 20px 0;">
                        <h4 style="margin: 0 0 10px 0; color: #1a237e;">Action Taken:</h4>
                        <div style="background: {risk_color}; color: white; padding: 15px; border-radius: 10px; font-weight: 600;">
                            {result['action']}
                        </div>
                    </div>
                    
                    {f'''
                    <div style="margin: 20px 0;">
                        <h4 style="margin: 0 0 10px 0; color: #1a237e;">Risk Factors Identified:</h4>
                        <div style="display: flex; flex-wrap: wrap; gap: 10px;">
                            {"".join([f'<span class="badge badge-danger">{factor}</span>' for factor in result['factors']])}
                        </div>
                    </div>
                    ''' if result['factors'] else ''}
                </div>
                ''', unsafe_allow_html=True)
    
    def render_ai_bots_page(self):
        """Render AI Bots control panel"""
        st.markdown('<div class="main-header">🤖 AI Bot Command Center</div>', unsafe_allow_html=True)
        
        # Bot Status Grid
        st.markdown('<div class="sub-header">Bot Status Dashboard</div>', unsafe_allow_html=True)
        
        bot_cols = st.columns(3)
        bots = list(self.ai_system.bots.values())
        
        for idx, bot in enumerate(bots):
            with bot_cols[idx % 3]:
                status_color = "#2e7d32" if bot['status'] == 'online' else "#c62828"
                st.markdown(f'''
                <div class="card" style="border-left-color: {bot['color']};">
                    <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 15px;">
                        <div style="display: flex; align-items: center; gap: 10px;">
                            <div style="font-size: 2rem;">{bot['name'].split()[0]}</div>
                            <div>
                                <h3 style="margin: 0; color: {bot['color']};">{bot['name'].split()[1]}</h3>
                                <small style="color: {status_color};">
                                    ● {bot['status'].upper()}
                                </small>
                            </div>
                        </div>
                    </div>
                    <div style="background: rgba(26, 35, 126, 0.05); padding: 10px; border-radius: 8px; margin: 10px 0;">
                        <small style="color: #666;">Uptime: 99.9% • Version: 4.2</small>
                    </div>
                    <div style="display: flex; gap: 5px; margin-top: 15px;">
                        <button style="background: {bot['color']}; color: white; border: none; 
                                padding: 8px 12px; border-radius: 8px; flex: 1; cursor: pointer; font-size: 0.9rem;">
                            View Logs
                        </button>
                        <button style="background: linear-gradient(135deg, #6c757d, #495057); color: white; border: none; 
                                padding: 8px 12px; border-radius: 8px; flex: 1; cursor: pointer; font-size: 0.9rem;">
                            Configure
                        </button>
                    </div>
                </div>
                ''', unsafe_allow_html=True)
        
        # CEO Bot Insights
        st.markdown('<div class="sub-header">CEO Bot Strategic Insights</div>', unsafe_allow_html=True)
        
        insights = self.ai_system.ceo_bot_analysis()
        for insight in insights:
            st.markdown(f'''
            <div class="bot-message">
                <div style="display: flex; align-items: start; gap: 15px;">
                    <div style="font-size: 2rem; color: #1a237e;">🤖</div>
                    <div style="flex: 1;">
                        {insight}
                        <div style="margin-top: 10px;">
                            <small style="color: #666;">Last updated: {datetime.now().strftime('%I:%M %p')}</small>
                        </div>
                    </div>
                </div>
            </div>
            ''', unsafe_allow_html=True)
        
        # Bot Communication Simulation
        st.markdown('<div class="sub-header">🤖 Live Bot Communication</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            # Chat interface
            st.markdown("**Real-time Bot Communication Feed**")
            
            sample_messages = [
                {"bot": "🔒 Security Bot", "message": "Detected unusual pattern: $7,500 transfer to new international recipient", "time": "Just now", "color": "#c62828"},
                {"bot": "🤖 CEO Bot", "message": "Analyzing transaction history: Customer has made similar transfers before. Risk: Low", "time": "2 min ago", "color": "#1a237e"},
                {"bot": "⚙️ Operations Bot", "message": "Executing transfer with enhanced verification protocol", "time": "3 min ago", "color": "#2e7d32"},
                {"bot": "💬 Customer Service Bot", "message": "Customer notified via push notification and email", "time": "4 min ago", "color": "#283593"},
                {"bot": "💰 Finance Bot", "message": "Updated liquidity forecast. Reserve levels optimal", "time": "5 min ago", "color": "#f57c00"}
            ]
            
            for msg in sample_messages:
                st.markdown(f'''
                <div class="bot-message">
                    <div style="display: flex; align-items: start; gap: 10px;">
                        <div style="font-size: 1.5rem;">{msg['bot'].split()[0]}</div>
                        <div style="flex: 1;">
                            <strong style="color: {msg['color']};">{msg['bot'].split()[1]}</strong><br>
                            {msg['message']}<br>
                            <small style="color: #666; font-size: 0.8rem;">{msg['time']}</small>
                        </div>
                    </div>
                </div>
                ''', unsafe_allow_html=True)
        
        with col2:
            # Manual Bot Command
            st.markdown("**Send Bot Command**")
            selected_bot = st.selectbox("Select Bot", ["CEO Bot", "Security Bot", "Operations Bot", "Customer Bot", "Finance Bot"])
            command = st.text_area("Command", placeholder="Enter command for AI bot...")
            
            if st.button("🚀 Execute Command", use_container_width=True):
                st.success(f"Command sent to {selected_bot}")
                st.balloons()
        
        # AI Performance Metrics
        st.markdown('<div class="sub-header">📊 AI Performance Metrics</div>', unsafe_allow_html=True)
        
        metrics_cols = st.columns(4)
        metrics = [
            ("AI Decision Accuracy", "99.2%", "+0.3%", "#2e7d32"),
            ("Fraud Detection Rate", "98.7%", "+1.2%", "#1a237e"),
            ("False Positive Rate", "0.8%", "-0.2%", "#f57c00"),
            ("Customer Satisfaction", "4.9/5.0", "Stable", "#283593")
        ]
        
        for idx, (metric, value, change, color) in enumerate(metrics):
            with metrics_cols[idx]:
                st.markdown(f'''
                <div class="card">
                    <h4 style="color: {color}; margin: 0 0 10px 0;">{metric}</h4>
                    <h2 style="margin: 10px 0; font-size: 2rem; color: {color};">{value}</h2>
                    <small style="color: #666;">{change} from last month</small>
                </div>
                ''', unsafe_allow_html=True)
    
    def render_investments_page(self):
        """Render investments page"""
        st.markdown('<div class="main-header">📈 AI-Powered Investments</div>', unsafe_allow_html=True)
        
        # Portfolio Overview
        st.markdown('<div class="sub-header">💰 Portfolio Overview</div>', unsafe_allow_html=True)
        
        portfolio_data = self.ai_system.customer_data['investments']
        
        # Create pie chart
        fig = px.pie(pd.DataFrame(portfolio_data), values='value', names='name', 
                    title='Investment Portfolio Allocation',
                    color_discrete_sequence=px.colors.sequential.Blues_r,
                    hole=0.3)
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
        
        # Investment Cards
        st.markdown('<div class="sub-header">Your Investments</div>', unsafe_allow_html=True)
        
        inv_cols = st.columns(2)
        for idx, investment in enumerate(portfolio_data):
            with inv_cols[idx % 2]:
                change_color = "#2e7d32" if "+" in investment['change'] else "#c62828"
                st.markdown(f'''
                <div class="card">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <h3 style="margin: 0; color: #1a237e;">{investment['name']}</h3>
                            <p style="margin: 5px 0; color: #666; font-size: 0.9rem;">United Union AI Managed Fund</p>
                        </div>
                        <div style="font-size: 2rem;">📊</div>
                    </div>
                    
                    <div style="margin: 20px 0;">
                        <div style="font-size: 2.5rem; font-weight: 700; color: #1a237e;">
                            ${investment['value']:,.2f}
                        </div>
                        <div style="color: {change_color}; font-weight: 600; font-size: 1.2rem;">
                            {investment['change']}
                        </div>
                    </div>
                    
                    <div style="display: flex; gap: 10px;">
                        <button style="background: linear-gradient(135deg, #2e7d32, #388e3c); color: white; border: none; 
                                padding: 10px 15px; border-radius: 8px; flex: 1; cursor: pointer;">
                            Buy More
                        </button>
                        <button style="background: linear-gradient(135deg, #c62828, #b71c1c); color: white; border: none; 
                                padding: 10px 15px; border-radius: 8px; flex: 1; cursor: pointer;">
                            Sell
                        </button>
                    </div>
                </div>
                ''', unsafe_allow_html=True)
        
        # AI Recommendations
        st.markdown('<div class="sub-header">🤖 AI Investment Recommendations</div>', unsafe_allow_html=True)
        
        recommendations = [
            {"action": "BUY", "asset": "Tech ETF (AI Focus)", "confidence": 92, "reason": "AI sector growing at 25% CAGR", "color": "#2e7d32"},
            {"action": "HOLD", "asset": "Government Bonds", "confidence": 88, "reason": "Stable returns during market volatility", "color": "#f57c00"},
            {"action": "SELL", "asset": "Traditional Retail Stocks", "confidence": 79, "reason": "Digital transition accelerating", "color": "#c62828"},
            {"action": "BUY", "asset": "Green Energy Fund", "confidence": 85, "reason": "Strong policy support and growth", "color": "#388e3c"}
        ]
        
        for rec in recommendations:
            st.markdown(f'''
            <div class="card">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div style="display: flex; align-items: center; gap: 15px;">
                        <div style="background: {rec['color']}; color: white; width: 50px; height: 50px; 
                                 border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 1.5rem;">
                            {"📈" if rec['action'] == 'BUY' else "⚖️" if rec['action'] == 'HOLD' else "📉"}
                        </div>
                        <div>
                            <div style="display: flex; align-items: center; gap: 10px;">
                                <span style="background: {rec['color']}; color: white; padding: 4px 12px; border-radius: 15px; font-weight: 600;">
                                    {rec['action']}
                                </span>
                                <strong style="font-size: 1.2rem;">{rec['asset']}</strong>
                            </div>
                            <p style="margin: 10px 0 0 0; color: #666;">{rec['reason']}</p>
                        </div>
                    </div>
                    <div style="text-align: right;">
                        <div style="font-size: 1.8rem; font-weight: 700; color: {rec['color']};">{rec['confidence']}%</div>
                        <small style="color: #666;">AI Confidence</small>
                    </div>
                </div>
                <button style="background: {rec['color']}; color: white; border: none; 
                        padding: 12px; border-radius: 10px; width: 100%; margin-top: 15px; cursor: pointer; font-weight: 600;">
                    Execute {rec['action']} Order
                </button>
            </div>
            ''', unsafe_allow_html=True)
    
    def render_security_page(self):
        """Render security dashboard"""
        st.markdown('<div class="main-header">🛡️ Security Center</div>', unsafe_allow_html=True)
        
        # Security Status
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f'''
            <div class="metric-card">
                <div style="font-size: 2rem; margin-bottom: 10px;">🛡️</div>
                <h3 style="margin: 0; font-size: 1rem; opacity: 0.9;">Threats Blocked</h3>
                <h2 style="margin: 10px 0; font-size: 1.8rem;">1,247</h2>
                <p style="margin: 0; font-size: 0.9rem;">Today: 12</p>
            </div>
            ''', unsafe_allow_html=True)
        
        with col2:
            st.markdown(f'''
            <div class="metric-card">
                <div style="font-size: 2rem; margin-bottom: 10px;">🤖</div>
                <h3 style="margin: 0; font-size: 1rem; opacity: 0.9;">AI Accuracy</h3>
                <h2 style="margin: 10px 0; font-size: 1.8rem;">99.1%</h2>
                <p style="margin: 0; font-size: 0.9rem;">False positives: 0.9%</p>
            </div>
            ''', unsafe_allow_html=True)
        
        with col3:
            st.markdown(f'''
            <div class="metric-card">
                <div style="font-size: 2rem; margin-bottom: 10px;">⚡</div>
                <h3 style="margin: 0; font-size: 1rem; opacity: 0.9;">Response Time</h3>
                <h2 style="margin: 10px 0; font-size: 1.8rem;">0.8s</h2>
                <p style="margin: 0; font-size: 0.9rem;">Avg. threat response</p>
            </div>
            ''', unsafe_allow_html=True)
        
        with col4:
            st.markdown(f'''
            <div class="metric-card">
                <div style="font-size: 2rem; margin-bottom: 10px;">💚</div>
                <h3 style="margin: 0; font-size: 1rem; opacity: 0.9;">System Health</h3>
                <h2 style="margin: 10px 0; font-size: 1.8rem;">100%</h2>
                <p style="margin: 0; font-size: 0.9rem;">All systems normal</p>
            </div>
            ''', unsafe_allow_html=True)
        
        # Security Dashboard
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Threat Map
            st.markdown('<div class="sub-header">🌍 Real-time Threat Map</div>', unsafe_allow_html=True)
            
            # Create threat map visualization
            fig = go.Figure()
            
            # Add threat locations
            locations = {
                'New York': {'lat': 40.7, 'lon': -74.0, 'threats': 45},
                'London': {'lat': 51.5, 'lon': -0.1, 'threats': 32},
                'Singapore': {'lat': 1.3, 'lon': 103.8, 'threats': 28},
                'Tokyo': {'lat': 35.7, 'lon': 139.7, 'threats': 19},
                'Mumbai': {'lat': 19.1, 'lon': 72.9, 'threats': 15}
            }
            
            for city, data in locations.items():
                fig.add_trace(go.Scattergeo(
                    lon=[data['lon']],
                    lat=[data['lat']],
                    text=[f"{city}<br>{data['threats']} threats"],
                    mode='markers',
                    marker=dict(
                        size=data['threats'] * 2,
                        color=data['threats'],
                        colorscale='Reds',
                        showscale=True,
                        line=dict(color='darkred', width=2)
                    ),
                    name=city
                ))
            
            fig.update_geos(
                projection_type="natural earth",
                showland=True,
                landcolor="lightgray",
                showocean=True,
                oceancolor="lightblue"
            )
            
            fig.update_layout(
                title='Global Threat Detection Heatmap',
                height=400,
                margin=dict(l=0, r=0, t=40, b=0)
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Security Controls
            st.markdown('<div class="sub-header">🔐 Security Controls</div>', unsafe_allow_html=True)
            
            controls = [
                ("Biometric Authentication", True, "#2e7d32"),
                ("Two-Factor Authentication", True, "#2e7d32"),
                ("AI Fraud Detection", True, "#2e7d32"),
                ("Transaction Monitoring", True, "#2e7d32"),
                ("Card Freeze Capability", True, "#2e7d32"),
                ("Geo-blocking", False, "#c62828"),
                ("Device Whitelisting", True, "#2e7d32"),
                ("Encrypted Backups", True, "#2e7d32")
            ]
            
            for control, enabled, color in controls:
                st.markdown(f'''
                <div style="display: flex; justify-content: space-between; align-items: center; 
                         padding: 12px; background: {"rgba(46, 125, 50, 0.1)" if enabled else "#f5f5f5"}; 
                         border-radius: 10px; margin-bottom: 8px; border-left: 4px solid {color};">
                    <span style="font-weight: 500;">{control}</span>
                    <span style="color: {"#2e7d32" if enabled else "#c62828"}; font-weight: 600;">
                        {"✅ ON" if enabled else "❌ OFF"}
                    </span>
                </div>
                ''', unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Quick Actions
            st.markdown("**⚡ Quick Actions**")
            if st.button("🔄 Freeze All Cards", use_container_width=True):
                st.success("All cards temporarily frozen for 24 hours")
            if st.button("🔍 Run Security Audit", use_container_width=True):
                with st.spinner("Running comprehensive security audit..."):
                    time.sleep(2)
                    st.success("Security audit completed. All systems secure!")
            if st.button("📊 View Security Report", use_container_width=True):
                st.info("Generating comprehensive security report...")
        
        # Recent Security Events
        st.markdown('<div class="sub-header">📋 Recent Security Events</div>', unsafe_allow_html=True)
        
        events = [
            {"time": "Today, 10:30 AM", "type": "Suspicious Login Attempt", "location": "New Device (iOS)", "action": "Blocked", "ai_confidence": 0.94, "severity": "high"},
            {"time": "Today, 09:15 AM", "type": "Large International Transfer", "location": "Wire to Singapore", "action": "2FA Required", "ai_confidence": 0.87, "severity": "medium"},
            {"time": "Yesterday, 03:45 PM", "type": "Phishing Attempt Blocked", "location": "Email Filter", "action": "Blocked", "ai_confidence": 0.96, "severity": "high"},
            {"time": "2 days ago, 11:20 AM", "type": "Card Skimming Alert", "location": "ATM Network", "action": "Card Replaced", "ai_confidence": 0.91, "severity": "medium"}
        ]
        
        for event in events:
            severity_color = "#c62828" if event['severity'] == 'high' else "#f57c00" if event['severity'] == 'medium' else "#2e7d32"
            
            st.markdown(f'''
            <div class="card">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div style="flex: 1;">
                        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 5px;">
                            <div style="width: 8px; height: 8px; background: {severity_color}; border-radius: 50%;"></div>
                            <strong>{event['type']}</strong>
                        </div>
                        <small style="color: #666;">{event['time']} • {event['location']}</small>
                    </div>
                    <div style="text-align: right;">
                        <div style="color: {severity_color}; font-weight: 600; font-size: 1.1rem;">
                            {event['action']}
                        </div>
                        <small>AI Confidence: {event['ai_confidence']*100:.0f}%</small>
                    </div>
                </div>
            </div>
            ''', unsafe_allow_html=True)
    
    def render_settings_page(self):
        """Render settings page"""
        st.markdown('<div class="main-header">⚙️ Account Settings</div>', unsafe_allow_html=True)
        
        user_info = self.auth.users[st.session_state.username]
        
        # Account Information
        st.markdown('<div class="sub-header">Account Information</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f'''
            <div class="card">
                <h3 style="margin: 0 0 20px 0; color: #1a237e;">Personal Details</h3>
                <div style="margin-bottom: 15px;">
                    <small style="color: #666;">Full Name</small>
                    <div style="font-weight: 600; font-size: 1.1rem;">{user_info['full_name']}</div>
                </div>
                <div style="margin-bottom: 15px;">
                    <small style="color: #666;">Email Address</small>
                    <div style="font-weight: 600; font-size: 1.1rem;">{user_info['email']}</div>
                </div>
                <div style="margin-bottom: 15px;">
                    <small style="color: #666;">Username</small>
                    <div style="font-weight: 600; font-size: 1.1rem;">{st.session_state.username}</div>
                </div>
                <button style="background: linear-gradient(135deg, #1a237e, #283593); color: white; border: none; 
                        padding: 12px; border-radius: 10px; width: 100%; cursor: pointer; margin-top: 10px;">
                    Edit Profile
                </button>
            </div>
            ''', unsafe_allow_html=True)
        
        with col2:
            st.markdown(f'''
            <div class="card">
                <h3 style="margin: 0 0 20px 0; color: #1a237e;">Account Details</h3>
                <div style="margin-bottom: 15px;">
                    <small style="color: #666;">Account Number</small>
                    <div style="font-weight: 600; font-size: 1.1rem; letter-spacing: 1px;">{user_info['account_number']}</div>
                </div>
                <div style="margin-bottom: 15px;">
                    <small style="color: #666;">Member Since</small>
                    <div style="font-weight: 600; font-size: 1.1rem;">{user_info['created_at'].split()[0]}</div>
                </div>
                <div style="margin-bottom: 15px;">
                    <small style="color: #666;">Last Login</small>
                    <div style="font-weight: 600; font-size: 1.1rem;">{user_info['last_login'] or 'Never'}</div>
                </div>
                <button style="background: linear-gradient(135deg, #6c757d, #495057); color: white; border: none; 
                        padding: 12px; border-radius: 10px; width: 100%; cursor: pointer; margin-top: 10px;">
                    View Statements
                </button>
            </div>
            ''', unsafe_allow_html=True)
        
        # Preferences
        st.markdown('<div class="sub-header">Preferences</div>', unsafe_allow_html=True)
        
        with st.form("preferences_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Notification Settings**")
                email_notifications = st.checkbox("Email Notifications", value=True)
                push_notifications = st.checkbox("Push Notifications", value=True)
                sms_alerts = st.checkbox("SMS Alerts", value=False)
                
            with col2:
                st.markdown("**Security Preferences**")
                auto_logout = st.selectbox("Auto-logout timer", ["15 minutes", "30 minutes", "1 hour", "Never"])
                show_balances = st.checkbox("Show balances on login", value=True)
                two_factor = st.checkbox("Two-factor authentication", value=True)
            
            if st.form_submit_button("💾 Save Preferences", use_container_width=True):
                st.success("Preferences saved successfully!")
        
        # Danger Zone
        st.markdown('<div class="sub-header" style="color: #c62828;">⚠️ Danger Zone</div>', unsafe_allow_html=True)
        
        st.markdown('''
        <div class="danger-card">
            <h3 style="margin: 0 0 15px 0; color: #c62828;">Critical Actions</h3>
            <p style="margin: 0 0 20px 0; color: #666;">
                These actions are irreversible. Please proceed with caution.
            </p>
            <div style="display: flex; gap: 10px;">
                <button style="background: linear-gradient(135deg, #c62828, #b71c1c); color: white; border: none; 
                        padding: 12px 20px; border-radius: 10px; cursor: pointer; flex: 1;">
                    Close Account
                </button>
                <button style="background: linear-gradient(135deg, #f57c00, #ef6c00); color: white; border: none; 
                        padding: 12px 20px; border-radius: 10px; cursor: pointer; flex: 1;">
                    Reset All Data
                </button>
            </div>
        </div>
        ''', unsafe_allow_html=True)
    
    def render_chat_interface(self):
        """Render AI chat interface"""
        st.markdown("---")
        st.markdown("### 💬 Chat with AI Banking Assistant")
        
        # Display chat history
        chat_container = st.container()
        with chat_container:
            for message in st.session_state.chat_history[-8:]:
                if message['sender'] == 'AI':
                    st.markdown(f'''
                    <div class="bot-message">
                        <div style="display: flex; align-items: start; gap: 10px;">
                            <div style="font-size: 1.2rem;">🤖</div>
                            <div>
                                <strong style="color: #1a237e;">AI Banking Assistant</strong><br>
                                {message["text"]}
                                <div style="margin-top: 5px;">
                                    <small style="color: #666;">{message["time"]}</small>
                                </div>
                            </div>
                        </div>
                    </div>
                    ''', unsafe_allow_html=True)
                else:
                    st.markdown(f'''
                    <div class="human-message">
                        <div style="display: flex; align-items: start; gap: 10px;">
                            <div style="font-size: 1.2rem;">👤</div>
                            <div>
                                <strong style="color: #283593;">You</strong><br>
                                {message["text"]}
                                <div style="margin-top: 5px;">
                                    <small style="color: #666;">{message["time"]}</small>
                                </div>
                            </div>
                        </div>
                    </div>
                    ''', unsafe_allow_html=True)
        
        # Chat input
        col1, col2 = st.columns([5, 1])
        with col1:
            user_input = st.text_input("Type your message:", placeholder="Ask about balances, transactions, loans, investments...", 
                                     label_visibility="collapsed", key="chat_input")
        with col2:
            send_clicked = st.button("Send", use_container_width=True, key="send_chat")
        
        if send_clicked and user_input:
            # Add user message
            st.session_state.chat_history.append({
                'sender': 'User',
                'text': user_input,
                'time': datetime.now().strftime('%I:%M %p')
            })
            
            # Get AI response
            ai_response = self.ai_system.customer_service_bot(user_input)
            st.session_state.chat_history.append({
                'sender': 'AI',
                'text': ai_response,
                'time': datetime.now().strftime('%I:%M %p')
            })
            
            # Clear input and rerun
            st.rerun()
    
    def run(self):
        """Main application runner"""
        
        if not st.session_state.authenticated:
            self.render_auth_pages()
        else:
            if not hasattr(self, 'ai_system') or self.ai_system is None:
                self.ai_system = AIBotSystem(st.session_state.username)
            
            self.render_sidebar()
            
            # Check for quick actions
            if hasattr(st.session_state, 'quick_action'):
                if st.session_state.quick_action == 'transfer':
                    st.info("💰 Quick Transfer: Use the Transfer form in the Dashboard")
                elif st.session_state.quick_action == 'statement':
                    st.success("📄 Downloading your account statement...")
                elif st.session_state.quick_action == 'card':
                    st.warning("💳 Card services loading...")
                elif st.session_state.quick_action == 'invest':
                    st.info("📊 Redirecting to investment portal...")
                del st.session_state.quick_action
            
            # Render selected page
            if st.session_state.page == 'dashboard':
                self.render_dashboard()
            elif st.session_state.page == 'accounts':
                self.render_accounts_page()
            elif st.session_state.page == 'transactions':
                self.render_transactions_page()
            elif st.session_state.page == 'ai_bots':
                self.render_ai_bots_page()
            elif st.session_state.page == 'investments':
                self.render_investments_page()
            elif st.session_state.page == 'security':
                self.render_security_page()
            elif st.session_state.page == 'settings':
                self.render_settings_page()
            
            # Always show chat at bottom
            self.render_chat_interface()

# Run the application
if __name__ == "__main__":
    app = BankingDashboard()
    app.run()