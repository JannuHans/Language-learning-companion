# 🔧 Troubleshooting Guide - Language Learning Companion

## 🚨 Common Issues and Solutions

### 1. **GenerationConfig Error**
```
TypeError: GenerationConfig.__init__() got an unexpected keyword argument 'stream'
```
**✅ Solution**: Fixed in the latest version. The error was caused by incorrect Gemini API parameters.

### 2. **Setup Page Not Working**
**Problem**: Setup page shows no tutor options or goes directly to chat.
**✅ Solution**: Fixed the `voices_by_features` initialization issue.

### 3. **Model Not Found Error**
```
404 models/gemini-pro is not found for API version v1beta
```
**✅ Solution**: Use the correct model name: `gemini-1.5-pro`

### 4. **API Key Errors**
```
ValueError: Gemini API key is required
```
**Solution**: 
- Check `keys.yml` file exists
- Verify API key is correct
- Run with `-k keys.yml` parameter

### 5. **Import Errors**
```
ModuleNotFoundError: No module named 'google.generativeai'
```
**Solution**: 
```bash
pip install google-generativeai
```

### 6. **Port Already in Use**
```
Address already in use
```
**Solution**: 
- Kill existing process: `taskkill /f /im python.exe` (Windows)
- Change port in `companion.py` (line ~470)
- Use different port: `app.run(port=5001)`

---

## 🧪 Testing Your Setup

### Test Gemini API
```bash
python test_gemini.py
```
This will:
- Verify your API key works
- Show available models
- Test basic functionality

### Test Application
```bash
python companion.py -k keys.yml
```
Then visit: `http://localhost:5000`

---

## 🔍 Debug Mode

Enable debug logging in `companion.py`:
```python
app.run(debug=True)
```

---

## 📋 Current Working Configuration

### Model Settings
- **Model**: `gemini-1.5-pro` ✅
- **Temperature**: 0.7
- **API**: Gemini (Google)

### Files
- `config.yml` - Main configuration
- `keys.yml` - API keys
- `test_gemini.py` - API test script

---

## 🚀 Quick Fixes

### If Setup Page is Blank
1. Check browser console for errors
2. Verify all static files exist
3. Check server logs in terminal

### If Chat Doesn't Work
1. Verify Gemini API key in `keys.yml`
2. Check model name is `gemini-1.5-pro`
3. Run `python test_gemini.py` to test API

### If Audio Issues
1. Audio features are simplified (placeholder)
2. Focus on text-based learning for now
3. Audio can be enhanced later

---

## 📞 Getting Help

1. **Check this guide** first
2. **Run test script**: `python test_gemini.py`
3. **Check server logs** in terminal
4. **Verify configuration** files
5. **Test in browser** console

---

## ✅ Status Check

- [ ] Gemini API working (`python test_gemini.py`)
- [ ] Application running (`python companion.py -k keys.yml`)
- [ ] Setup page accessible (`/setup`)
- [ ] Chat functionality working
- [ ] No error messages in terminal

---

**Need more help? Check the `USAGE_GUIDE.md` for detailed instructions!**
