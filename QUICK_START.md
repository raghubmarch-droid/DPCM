# 🚀 Quick Start Guide - DPCM Application

## Step 1: Install Python Dependencies

Open your terminal and run:

```bash
pip install streamlit plotly pandas groq python-dotenv
```

Or use the requirements file:

```bash
pip install -r requirements.txt
```

## Step 2: Get Your Groq API Key

1. Go to [console.groq.com](https://console.groq.com)
2. Sign up for a FREE account
3. Navigate to "API Keys" in the dashboard
4. Click "Create API Key"
5. Copy the generated key (starts with `gsk_`)

**Why Groq?**
- ⚡ Ultra-fast inference (faster than OpenAI)
- 🆓 Generous free tier
- 🤖 Access to Llama 3.3 70B model
- 🔒 Secure and reliable

## Step 3: Run the Application

In your terminal, navigate to the application directory and run:

```bash
streamlit run dpcm_app.py
```

You should see output like:
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

## Step 4: Configure the AI Assistant

1. The application will open in your browser
2. Look for the **sidebar** on the left
3. Find the "🤖 AI Configuration" section
4. Paste your Groq API key in the text field
5. The AI features will now be enabled!

## Step 5: Explore the Application

### Dashboard (📊)
- View consent metrics
- See visual analytics
- Generate AI-powered insights

### Consent Records (📝)
- Browse all consent records
- Export data to CSV
- Request new consents

### AI Assistant (🤖)
- Ask questions about consent data
- Get DPDPA compliance guidance
- Explore suggested queries

### Analytics (📈)
- View consent trends
- Analyze by processing activity
- Monitor compliance metrics

### Templates (⚙️)
- Access privacy notice templates
- Use consent request templates
- Get withdrawal confirmation formats

## Common Commands

### Start the app:
```bash
streamlit run dpcm_app.py
```

### Start on a different port:
```bash
streamlit run dpcm_app.py --server.port 8502
```

### Run with auto-reload:
```bash
streamlit run dpcm_app.py --server.runOnSave true
```

## Sample AI Questions to Try

Once your API key is configured, try these queries in the AI Assistant:

1. **Compliance Analysis**
   - "What is the current status of consents and what are the compliance implications?"

2. **DPDPA Requirements**
   - "What are the key DPDPA 2023 requirements for consent management?"

3. **Withdrawal Handling**
   - "How should we handle consent withdrawals according to DPDPA?"

4. **Data Analysis**
   - "Analyze the consent data and identify any compliance risks"

5. **Best Practices**
   - "What are the best practices for obtaining valid consent under DPDPA?"

## Troubleshooting

### Issue: Module not found
**Solution**: Install dependencies again
```bash
pip install -r requirements.txt
```

### Issue: Port already in use
**Solution**: Use a different port
```bash
streamlit run dpcm_app.py --server.port 8502
```

### Issue: Groq API errors
**Solution**: 
- Verify your API key is correct
- Check you have API credits
- Ensure stable internet connection

### Issue: Slow loading
**Solution**: 
- Check internet connection
- Restart the application
- Clear browser cache

## Next Steps

1. **Customize the data**: Edit `generate_sample_data()` in the code to match your organization's consent categories

2. **Add real database**: Integrate with PostgreSQL, MySQL, or MongoDB for production use

3. **Enhance security**: Add authentication using Streamlit's auth features

4. **Deploy to production**: Use Streamlit Cloud, AWS, or Docker for deployment

## Tips for Best Experience

✅ Use Chrome or Firefox for best compatibility
✅ Enable JavaScript in your browser
✅ Keep the terminal window open while using the app
✅ Don't share your Groq API key publicly
✅ Use the export feature to backup consent records

## Need Help?

- **Streamlit Docs**: [docs.streamlit.io](https://docs.streamlit.io)
- **Groq Docs**: [console.groq.com/docs](https://console.groq.com/docs)
- **DPDPA Act**: Search for "Digital Personal Data Protection Act 2023"

---

**Ready to ensure DPDPA compliance with AI-powered consent management!** 🎉
