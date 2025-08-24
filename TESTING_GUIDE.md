# 🧪 Testing and Running Guide

## 🚀 **Quick Start Options**

### **Option 1: Fast Startup (Recommended)**
```bash
# Run with AI models disabled for faster startup
python start_app.py
```

### **Option 2: Direct Streamlit Run**
```bash
# Run from app directory
cd app
streamlit run app.py

# Or run from root directory
streamlit run app/app.py
```

### **Option 3: With Environment Variables**
```bash
# Create .env file first (copy from template.env)
cp template.env .env

# Edit .env to disable AI models for faster startup
# Set: ENABLE_AI_MODELS=false and SKIP_AI_MODELS=true

# Run the application
streamlit run app/app.py
```

## ⚡ **Performance Optimization**

### **Fast Startup Configuration**
To start the application quickly without downloading AI models:

1. **Create `.env` file** (copy from `template.env`)
2. **Set these variables**:
   ```env
   ENABLE_AI_MODELS=false
   SKIP_AI_MODELS=true
   ```
3. **Run the application**

### **AI Models Loading Time**
- **First run**: 2-5 minutes (downloading models)
- **Subsequent runs**: 30-60 seconds (loading cached models)
- **With AI disabled**: 5-10 seconds

## 🧪 **Testing the Application**

### **1. Basic Functionality Test**
```bash
# Run unit tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_basic.py -v
```

### **2. Manual Testing Checklist**

#### **Home Page**
- [ ] Application loads without errors
- [ ] Language selector works (English/Hindi)
- [ ] Navigation sidebar appears
- [ ] Welcome message displays correctly

#### **Contribute Page**
- [ ] Form fields are present
- [ ] File upload works
- [ ] Form submission works
- [ ] Success message appears

#### **Dashboard Page**
- [ ] Statistics display correctly
- [ ] Charts render properly
- [ ] Data tables show information

#### **About Page**
- [ ] Information displays correctly
- [ ] Links work properly

### **3. Database Testing**
```bash
# Check if database is created
ls -la data/

# Check database contents (if SQLite is available)
sqlite3 data/corpus.db ".tables"
sqlite3 data/corpus.db "SELECT COUNT(*) FROM contributions;"
```

## 🔧 **Troubleshooting**

### **Common Issues**

#### **1. Import Errors**
```bash
# Error: No module named 'app.app'
# Solution: Run from correct directory
cd app && streamlit run app.py
```

#### **2. Port Already in Use**
```bash
# Error: Port 8501 is already in use
# Solution: Use different port
streamlit run app/app.py --server.port 8502
```

#### **3. AI Models Not Loading**
```bash
# Error: Timeout downloading models
# Solution: Disable AI models in .env
ENABLE_AI_MODELS=false
SKIP_AI_MODELS=true
```

#### **4. Database Errors**
```bash
# Error: Database locked or permission denied
# Solution: Check directory permissions
mkdir -p data
chmod 755 data
```

### **Debug Mode**
```bash
# Run with debug information
DEBUG=true streamlit run app/app.py

# Check logs
tail -f logs/app.log
```

## 📊 **Performance Testing**

### **Load Testing**
```bash
# Test with multiple contributions
# Use the web interface to add 10-20 test entries
# Check dashboard statistics
```

### **File Upload Testing**
```bash
# Test different file types
# - PNG images
# - JPG images
# - Large files (>5MB)
# - Invalid file types
```

### **Language Testing**
```bash
# Test multilingual support
# - Switch between English and Hindi
# - Submit content in different languages
# - Check language detection
```

## 🐛 **Error Reporting**

### **When Reporting Issues**
Include:
1. **Error message** (full traceback)
2. **Environment**: OS, Python version, Streamlit version
3. **Steps to reproduce**
4. **Expected vs actual behavior**
5. **Configuration**: `.env` settings (without sensitive data)

### **Log Files**
- **Application logs**: `logs/app.log`
- **Streamlit logs**: Console output
- **Database logs**: Check SQLite/JSON files

## 🔄 **Continuous Testing**

### **Automated Testing**
```bash
# Run all tests
python -m pytest tests/ -v --cov=app

# Run tests with coverage report
python -m pytest tests/ -v --cov=app --cov-report=html

# Run tests in parallel
python -m pytest tests/ -n auto
```

### **Integration Testing**
```bash
# Test complete workflow
1. Start application
2. Navigate to Contribute page
3. Fill form and submit
4. Check Dashboard for new entry
5. Verify data persistence
```

## 📱 **Mobile Testing**

### **Responsive Design**
- [ ] Test on mobile browsers
- [ ] Check form usability on small screens
- [ ] Verify image upload works on mobile
- [ ] Test touch interactions

### **Offline Testing**
- [ ] Test with slow internet connection
- [ ] Verify fallback mechanisms work
- [ ] Check local storage functionality

## 🚀 **Deployment Testing**

### **Hugging Face Spaces**
```bash
# Test deployment configuration
# Check app.py in root directory
# Verify requirements.txt
# Test with minimal dependencies
```

### **Local Production**
```bash
# Test production settings
APP_ENV=production DEBUG=false streamlit run app/app.py
```

## 📈 **Performance Benchmarks**

### **Startup Time**
- **With AI models**: 2-5 minutes (first run), 30-60 seconds (cached)
- **Without AI models**: 5-10 seconds
- **Cold start**: 10-15 seconds

### **Response Time**
- **Page load**: <2 seconds
- **Form submission**: <1 second
- **File upload**: Depends on file size
- **Dashboard rendering**: <3 seconds

### **Memory Usage**
- **Base application**: ~100-200MB
- **With AI models**: ~2-4GB
- **Per user session**: ~50-100MB

## 🎯 **Success Criteria**

### **Functional Requirements**
- [ ] Application starts without errors
- [ ] All pages load correctly
- [ ] Form submission works
- [ ] Data persistence functions
- [ ] Multilingual support works
- [ ] File upload handles various formats

### **Performance Requirements**
- [ ] Startup time <30 seconds (without AI)
- [ ] Page load time <3 seconds
- [ ] Form submission <2 seconds
- [ ] Memory usage <500MB (without AI)

### **User Experience**
- [ ] Intuitive navigation
- [ ] Responsive design
- [ ] Clear error messages
- [ ] Loading indicators
- [ ] Success feedback

## 📞 **Getting Help**

### **Resources**
- **Documentation**: `README.md`, `DEPLOYMENT.md`
- **Configuration**: `template.env`, `ENV_SETUP.md`
- **Issues**: Check existing issues in repository
- **Community**: Streamlit community forums

### **Support Channels**
- **GitHub Issues**: For bug reports and feature requests
- **Documentation**: For setup and configuration help
- **Community**: For general questions and discussions
