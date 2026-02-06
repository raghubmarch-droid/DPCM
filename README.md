# DPCM - Data Principal Consent Management System

A modern, AI-powered consent management tool built with Python, Streamlit, and Groq's LLM for compliance with the Digital Personal Data Protection Act (DPDPA), 2023.

## 🌟 Features

### Core Functionality
- **Consent Dashboard**: Real-time visualization of consent status and metrics
- **Consent Records Management**: Track and manage all consent requests
- **AI-Powered Assistant**: Get intelligent insights using Groq's Llama 3.3 70B model
- **Advanced Analytics**: Trends, activity analysis, and compliance metrics
- **Template Library**: Pre-built consent notice templates

### Key Capabilities
- ✅ Multi-status tracking (Consented, Deemed Consent, Withdrawn, Not Delivered)
- ✅ Processing activity categorization
- ✅ File manager assignment
- ✅ Timestamp tracking for compliance
- ✅ Interactive visualizations with Plotly
- ✅ LLM-powered compliance insights
- ✅ Export functionality for audit trails

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Groq API key (free at [console.groq.com](https://console.groq.com))

### Installation

1. **Clone or download the files**

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run dpcm_app.py
```

4. **Access the application**
   - The app will open in your browser at `http://localhost:8501`
   - Enter your Groq API key in the sidebar to enable AI features

## 🔑 Getting a Groq API Key

1. Visit [console.groq.com](https://console.groq.com)
2. Sign up for a free account
3. Navigate to "API Keys" section
4. Create a new API key
5. Copy the key and paste it in the application sidebar

**Note**: Groq offers generous free tier with fast inference!

## 📊 Application Modules

### 1. Dashboard
- **Real-time Metrics**: Track consented, deemed consent, withdrawn, and not delivered statuses
- **Visual Analytics**: Bar charts and pie charts for status distribution
- **AI Insights**: Generate compliance insights with one click

### 2. Consent Records
- **Tabular View**: Complete consent records with all details
- **Export Function**: Download records as CSV for reporting
- **Action Buttons**: Quick access to consent request workflows

### 3. AI Assistant
- **Natural Language Queries**: Ask questions about consent data
- **Compliance Guidance**: Get DPDPA 2023 compliance recommendations
- **Suggested Queries**: Pre-built questions for common scenarios
- **Context-Aware Responses**: AI analyzes your actual consent data

### 4. Analytics
- **Trend Analysis**: Track consent requests over time
- **Activity Distribution**: Visualize consent by processing activity
- **Compliance Metrics**: Monitor consent rate and withdrawal rate with gauge charts

### 5. Templates
- **Privacy Notices**: DPDPA-compliant privacy notice templates
- **Consent Requests**: Structured consent request formats
- **Withdrawal Confirmations**: Professional withdrawal acknowledgments
- **Data Access Requests**: Templates for data subject requests

## 🤖 AI Features

### Powered by Groq Llama 3.3 70B

The application uses Groq's ultra-fast LLM inference for:

1. **Consent Analysis**: Analyze consent data and provide insights
2. **Compliance Checking**: Validate against DPDPA 2023 requirements
3. **Question Answering**: Answer natural language queries about consent management
4. **Insight Generation**: Automatically generate compliance recommendations

### Example AI Queries
- "What is the current status of consents and compliance implications?"
- "How should we handle consent withdrawals according to DPDPA?"
- "What are the key requirements for valid consent under DPDPA 2023?"
- "Analyze consent trends and suggest improvements"

## 📋 DPDPA 2023 Compliance

This tool helps ensure compliance with key DPDPA requirements:

### Valid Consent Requirements
- ✅ **Specific**: Consent for each processing activity
- ✅ **Freely Given**: No coercion or bundling
- ✅ **Informed**: Clear notice provided
- ✅ **Unambiguous**: Affirmative action required

### Data Principal Rights
- ✅ Right to access data
- ✅ Right to correction
- ✅ Right to erasure
- ✅ Right to withdraw consent
- ✅ Right to nominate

### Record Keeping
- ✅ Timestamp tracking for all consent actions
- ✅ Audit trail maintenance
- ✅ Consent lifecycle management
- ✅ Status tracking and reporting

## 🛠️ Technical Architecture

### Technology Stack
- **Frontend Framework**: Streamlit 1.31.0
- **Data Processing**: Pandas 2.2.0
- **Visualization**: Plotly 5.18.0
- **AI/LLM**: Groq API with Llama 3.3 70B
- **Language**: Python 3.8+

### Key Libraries
```python
streamlit==1.31.0      # Web application framework
plotly==5.18.0         # Interactive visualizations
pandas==2.2.0          # Data manipulation
groq==0.4.2            # LLM integration
python-dotenv==1.0.0   # Environment management
```

## 📁 Project Structure

```
dpcm_app/
├── dpcm_app.py           # Main application file
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🎨 Customization

### Adding New Processing Activities
Edit the sample data generation in `generate_sample_data()`:

```python
'Processing Activity': [
    'Your New Activity',
    # ... more activities
]
```

### Modifying Status Types
Update the status list and color mappings:

```python
'Status': ['Consented', 'Your Custom Status', ...]

color_discrete_map={
    'Your Custom Status': '#HEXCOLOR'
}
```

### Adding Custom Templates
Add new template types in the `show_templates()` function.

## 🔒 Security Considerations

- API keys are never stored permanently
- Use environment variables for production deployment
- Implement authentication for production use
- Regular audit of consent records
- Encrypt sensitive data at rest

## 📈 Future Enhancements

- [ ] Database integration (PostgreSQL/MySQL)
- [ ] User authentication and role-based access
- [ ] Email notification system
- [ ] Multi-language support
- [ ] Advanced reporting and dashboards
- [ ] Integration with existing CRM systems
- [ ] Automated consent expiry reminders
- [ ] Bulk import/export functionality
- [ ] API endpoints for third-party integration
- [ ] Mobile responsive design

## 🐛 Troubleshooting

### Common Issues

**Issue**: "Groq API key not working"
- **Solution**: Verify your API key is correct and active at console.groq.com

**Issue**: "Module not found errors"
- **Solution**: Run `pip install -r requirements.txt` again

**Issue**: "Port already in use"
- **Solution**: Stop other Streamlit instances or use `streamlit run dpcm_app.py --server.port 8502`

**Issue**: "LLM responses are slow"
- **Solution**: Groq is typically very fast. Check your internet connection.

## 📝 License

This is a demonstration application. Modify and use as needed for your organization.

## 🤝 Contributing

Suggestions and improvements are welcome! This is a starter template that can be extended based on your requirements.

## 📞 Support

For questions or issues:
1. Check the troubleshooting section
2. Review Groq documentation: [console.groq.com/docs](https://console.groq.com/docs)
3. Review Streamlit documentation: [docs.streamlit.io](https://docs.streamlit.io)

## 🎯 Use Cases

This DPCM tool is ideal for:
- **Enterprises**: Managing consent at scale
- **Healthcare**: HIPAA and DPDPA compliance
- **Finance**: Regulatory compliance
- **E-commerce**: Customer consent management
- **SaaS**: User data processing consent
- **Marketing**: Campaign consent tracking

## 💡 Best Practices

1. **Regular Audits**: Review consent records monthly
2. **Automated Reminders**: Set up expiry notifications
3. **Staff Training**: Ensure team understands DPDPA requirements
4. **Documentation**: Maintain detailed audit trails
5. **User Education**: Provide clear privacy notices
6. **Timely Response**: Honor withdrawal requests immediately

## 🌐 Deployment

### Local Development
```bash
streamlit run dpcm_app.py
```

### Production Deployment

**Streamlit Cloud**:
1. Push code to GitHub
2. Connect repository at share.streamlit.io
3. Deploy with one click

**Docker**:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "dpcm_app.py"]
```

**Other Options**:
- Heroku
- AWS EC2
- Google Cloud Run
- Azure App Service

---

**Built with ❤️ for Data Privacy and DPDPA Compliance**
