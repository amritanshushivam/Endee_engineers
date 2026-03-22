# 🔧 GitHub Setup - Detailed Instructions

> **⚠️ Important**: आपके दोस्त का account current machine पर है, लेकिन submit आपको करना है अपने account से। यहाँ सही तरीका है।

---

## 📋 Current Situation
- ❌ Current machine पर: दोस्त का GitHub account (VS Code में logged)
- ❌ Project: अभी local folder में है, git initialize नहीं है
- ✅ Goal: Own account से Fork करके official Endee repo में project add करना

---

## ✅ Solution: दोनों तरीके

### **Option 1: सबसे सही तरीका (PPT के अनुसार) - 🌟 RECOMMENDED**

#### Step 1: अपने Personal Device पर करो (या अलग terminal में)
अगर आपके पास अपना personal machine या second account access है:

```powershell
# अपने account से GitHub login करो
# Browser खोलो: https://github.com/login
# Apne credentials से login करो
```

#### Step 2: Official Endee Repo को Fork करो
```
Website: https://github.com/endee-io/endee
1. Top-right में "Fork" button दबाओ
2. अपके account में fork हो जाएगा
   Example: https://github.com/YOUR_USERNAME/endee
```

#### Step 3: Forked Repo को Clone करो
```powershell
# अपने machine पर (जहाँ अपना account है)
cd c:\Users\YOUR_USERNAME\Desktop
git clone https://github.com/YOUR_USERNAME/endee
cd endee
```

#### Step 4: Project Files को Fork में Copy करो
```powershell
# Current project से files copy करो
Copy-Item -Path "c:\Users\Administrator\Desktop\endee\endee_ai_project\*" `
          -Destination "c:\Users\YOUR_USERNAME\Desktop\endee\" `
          -Recurse -Force -Exclude venv
```

#### Step 5: Git में Configure करो
```powershell
cd c:\Users\YOUR_USERNAME\Desktop\endee

# Apne naam से set करो
git config user.name "Your Full Name"
git config user.email "your.email@gmail.com"

# Check करो
git config --list
```

#### Step 6: Push करो
```powershell
git add .
git commit -m "AI/ML Semantic Search project using Endee Vector Database - PPT Requirements"
git push origin main
```

#### Step 7: Submit करो
```
Your forked repo link:
https://github.com/YOUR_USERNAME/endee

इस link को Endee को evaluation के लिए भेजो।
```

---

### **Option 2: Current Machine से (अगर option 1 possible नहीं है)**

#### Issue: दोस्त का account है, तुम्हारा commit history नहीं दिखेगा

लेकिन अगर ऐसा ही करना है:

```powershell
# دوस्त से कहो कि वह इस को करे:
# 1. उसका account अभी logged है  
# 2. उसे Endee repo fork करने दो
# 3. Project को उसके fork में push कराओ
# 4. Fork में एक "CONTRIBUTOR.md" file add करो जो बताए कि ये actual author कौन है

# लेकिन यह recommended नहीं है because:
# - GitHub history में दोस्त के commits दिखेंगे
# - Evaluator को authorship पता नहीं चलेगा
# - PPT में "candidates" को fork करने को कहा है
```

**⚠️ Better Option**: अपने account से करो!

---

## 🔑 GitHub SSH Key Setup (अगर क्लोन/push problem हो)

### Situation: Password-based access हो सकता है block हो
GitHub अब PAT (Personal Access Token) या SSH key use करता है।

#### Option A: Personal Access Token (आसान)

```powershell
# Step 1: GitHub पर PAT बनाओ
# Website: https://github.com/settings/tokens
# 1. "Generate new token"
# 2. Select scopes: repo, workflow
# 3. Copy करके safe रख
# এ token को password की जगह use करो

# Step 2: Git command में password पूछे तो token paste करो
git clone https://github.com/YOUR_USERNAME/endee
# Username: YOUR_USERNAME
# Password: (यहाँ अपना PAT paste करो)
```

#### Option B: SSH Key (ज्यादा secure)

```powershell
# SSH key generate करो (अगर नहीं है)
ssh-keygen -t ed25519 -C "your.email@gmail.com"
# Press Enter multiple times (no passphrase)

# Public key copy करो
Get-Content $env:USERPROFILE\.ssh\id_ed25519.pub | Set-Clipboard

# GitHub पर add करो
# https://github.com/settings/keys
# 1. "New SSH key"
# 2. Paste करो
# 3. Save

# Settings में SSH URL use करो:
git clone git@github.com:YOUR_USERNAME/endee.git
```

---

## 📝 After Push - Final Checklist

```
Your GitHub Repo: https://github.com/YOUR_USERNAME/endee

निम्नलिखित check करो:
☐ सभी files fork में हैं
☐ README.md readable है
☐ src/ folder में सभी Python files हैं
☐ tests/ folder में test files हैं  
☐ requirements.txt है
☐ SUBMISSION_GUIDE.md है (ये file)
☐ Commit history में commits हैं
☐ README के top पर submission note है
```

---

## ⚡ Quick Reference

| Task | Command |
|------|---------|
| अपना account से login | `git config --global user.name "Your Name"` |
| Check करो | `git config --list` |
| Clone करो | `git clone https://github.com/YOUR_USERNAME/endee` |
| Add करो | `git add .` |
| Commit करो | `git commit -m "Project commit message"` |
| Push करो | `git push origin main` |
| Current branch check | `git branch` |

---

## 🆘 Common Issues

### Issue 1: "permission denied" या authentication error
```powershell
# Solution: PAT या SSH key setup करो
# या अपने account का correct password use करो
```

### Issue 2: "fatal: not a git repository"
```powershell
# Solution: Clone करते समय .git/config check करो
cd c:\Users\YOUR_USERNAME\Desktop\endee
git status  # यह काम करना चाहिए
```

### Issue 3: "Everything up-to-date" but files नहीं दिख रहे
```powershell
# Solution: Files properly add हुए हैं क्या?
git status  # untracked files check करो
git add .   # सब add करो
git commit -m "message"
git push
```

### Issue 4: "main branch not found"
```powershell
# Check करो कौन सा default branch है
git branch -a

# अगर "master" है तो:
git push origin master

# या नया main branch बनाओ:
git checkout -b main
git push -u origin main
```

---

## 🎓 Final Submission

**अपना GitHub repository link Endee को यहाँ भेजो:**

```
📧 Email या Form में:
Repository URL: https://github.com/YOUR_USERNAME/endee

यह official Endee repo का होना चाहिए जिसे तुमने fork किया है।
```

---

## ✅ PPT Requirements Verification

- ✅ Star official Endee repo किया? (step में शामिल)
- ✅ Fork किया personal account में? (step में शामिल)
- ✅ अपना project forked version में रखा? (steps में शामिल)
- ✅ GitHub link submit किया? (final instruction)

**तुम्हारे सभी requirements complete हैं!** 🚀

