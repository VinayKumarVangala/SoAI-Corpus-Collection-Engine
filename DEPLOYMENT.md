# 🚀 Deployment Guide

This guide covers deploying the Corpus Collection Engine to various platforms.

## 📋 Prerequisites

- Python 3.8 or higher
- Git
- Required dependencies (see `requirements.txt`)

## 🏠 Local Development

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/corpus-collection-engine.git
cd corpus-collection-engine
```

### 2. Set Up Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
# Option 1: Run from app directory
streamlit run app/app.py

# Option 2: Run from root directory
streamlit run app.py
```

The application will be available at `http://localhost:8501`

## ☁️ Hugging Face Spaces Deployment

### 1. Create a New Space

1. Go to [Hugging Face Spaces](https://huggingface.co/spaces)
2. Click "Create new Space"
3. Choose "Streamlit" as the SDK
4. Set visibility (public or private)
5. Click "Create Space"

### 2. Upload Your Code

**Option A: Using Git**

```bash
# Add Hugging Face as remote
git remote add huggingface https://huggingface.co/spaces/your-username/corpus-collection-engine

# Push to Hugging Face
git push huggingface main
```

**Option B: Using Web Interface**

1. Upload all project files through the web interface
2. Ensure `app.py` is in the root directory
3. Include `requirements.txt`

### 3. Configure Space Settings

In your Space settings, ensure:

- **SDK**: Streamlit
- **Python version**: 3.8 or higher
- **Hardware**: CPU (default) or GPU if needed for AI models

### 4. Environment Variables (Optional)

Add these environment variables if needed:

```
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
```

### 5. Build and Deploy

The Space will automatically build and deploy your application. Monitor the build logs for any issues.

## 🌐 Other Deployment Options

### Heroku

1. **Create Heroku App**
   ```bash
   heroku create your-app-name
   ```

2. **Add Buildpacks**
   ```bash
   heroku buildpacks:add heroku/python
   ```

3. **Create Procfile**
   ```
   web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
   ```

4. **Deploy**
   ```bash
   git push heroku main
   ```

### Docker

1. **Create Dockerfile**
   ```dockerfile
   FROM python:3.9-slim
   
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   
   COPY . .
   EXPOSE 8501
   
   CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
   ```

2. **Build and Run**
   ```bash
   docker build -t corpus-engine .
   docker run -p 8501:8501 corpus-engine
   ```

### Railway

1. Connect your GitHub repository to Railway
2. Railway will automatically detect the Python project
3. Set the start command: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`
4. Deploy automatically on git push

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `STREAMLIT_SERVER_PORT` | Port for Streamlit server | `8501` |
| `STREAMLIT_SERVER_ADDRESS` | Server address | `localhost` |
| `DATABASE_PATH` | Path to SQLite database | `data/corpus.db` |
| `UPLOAD_DIR` | Directory for file uploads | `data/uploads` |

### Streamlit Configuration

Create `.streamlit/config.toml` for custom configuration:

```toml
[server]
port = 8501
address = "0.0.0.0"

[browser]
gatherUsageStats = false

[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
```

## 📊 Monitoring and Maintenance

### Health Checks

The application includes basic health monitoring:

- Database connectivity
- File system access
- AI model availability

### Logs

Monitor application logs for:

- User contributions
- Error messages
- Performance metrics

### Backup

Regular backup recommendations:

- Database files (`data/corpus.db`)
- Uploaded images (`data/uploads/`)
- Configuration files

## 🚨 Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Find process using port 8501
   lsof -i :8501
   # Kill process
   kill -9 <PID>
   ```

2. **Dependencies Not Found**
   ```bash
   # Reinstall dependencies
   pip install -r requirements.txt --force-reinstall
   ```

3. **Database Errors**
   ```bash
   # Check database file permissions
   ls -la data/
   # Recreate database if needed
   rm data/corpus.db
   ```

4. **Memory Issues**
   - Reduce image upload size limits
   - Optimize AI model loading
   - Use lighter models for production

### Performance Optimization

1. **Enable Caching**
   ```python
   @st.cache_data
   def expensive_function():
       # Your expensive computation
       pass
   ```

2. **Optimize Images**
   - Use WebP format
   - Implement lazy loading
   - Compress images

3. **Database Optimization**
   - Add indexes for frequently queried columns
   - Implement connection pooling
   - Regular database maintenance

## 🔒 Security Considerations

1. **Input Validation**
   - Validate all user inputs
   - Sanitize file uploads
   - Implement rate limiting

2. **Data Protection**
   - Encrypt sensitive data
   - Implement user authentication (future)
   - Regular security audits

3. **Access Control**
   - Restrict file system access
   - Implement proper error handling
   - Log security events

## 📈 Scaling

### Horizontal Scaling

- Use load balancers
- Implement session management
- Use external databases (PostgreSQL, MongoDB)

### Vertical Scaling

- Increase server resources
- Optimize code performance
- Use CDN for static assets

## 📞 Support

For deployment issues:

1. Check the [Streamlit documentation](https://docs.streamlit.io/)
2. Review [Hugging Face Spaces docs](https://huggingface.co/docs/hub/spaces)
3. Open an issue in the project repository

---

**Happy Deploying! 🚀**
