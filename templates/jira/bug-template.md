# JIRA Bug Template

**Bug Title Format**: `[SEVERITY] - [COMPONENT] - [BRIEF DESCRIPTION]`  
*Example: "P1 - Checkout - Payment button disabled for returning users"*

---

## 🚨 TL;DR for Developers

- **What's Broken**: [Core issue in one sentence]
- **Where**: [Specific component/page/flow affected]
- **Impact**: [User impact and business impact]
- **Workaround**: [Current workaround if any, or "None available"]

---

## 🐛 Bug Details

### Environment Information

| Field | Value |
|-------|-------|
| **Environment** | [Production / Staging / Development / QA] |
| **First Detected** | [YYYY-MM-DD HH:MM timezone] |
| **Frequency** | [Always / Sometimes (~X%) / Rarely] |
| **Browser(s)** | [Chrome 120+, Safari 17+, Firefox 121+, Edge] |
| **Device(s)** | [Desktop / Mobile / Tablet - specific models if relevant] |
| **User Type** | [Admin / Standard User / Guest / Specific Role] |
| **Account** | [Test account email or ID for reproduction] |
| **URL** | [Direct link to reproduce the issue] |
| **Component** | [Specific product area affected] |

### Bug Summary

**What's Happening** (Actual Behavior):  
[Clear description of the incorrect behavior. Be specific about what the user sees/experiences]

**What Should Happen** (Expected Behavior):  
[Description of the correct behavior based on requirements]

**Business Impact**:  
[How this affects users and business operations. Include metrics if available]

**User Impact**:
- Number of users affected: [Estimate]
- Severity for users: [Blocking/Degraded/Minor]
- Customer complaints: [Yes/No - include ticket numbers if yes]

---

## 📋 Reproduction Steps

### Prerequisites
- [ ] [Required setup step 1, e.g., "User must be logged in"]
- [ ] [Required setup step 2, e.g., "User must have items in cart"]
- [ ] [Specific test data needed, e.g., "Product SKU: TEST-123"]

### Steps to Reproduce

1. **Navigate to**: [Specific URL or navigation path]
   - Example: Go to https://app.example.com/checkout
   
2. **Action**: [Exact user action with specific data]
   - Example: Click "Add to Cart" for product "Blue Widget"
   
3. **Action**: [Next step with specific values]
   - Example: Enter quantity "2" and click "Update"
   
4. **Action**: [Continue with precise steps]
   - Example: Click "Proceed to Checkout"
   
5. **Observe**: [What happens that shouldn't]
   - Example: Payment button is disabled despite valid cart

### Reproduction Rate
- **Frequency**: [100% / 75% / 50% / 25% / Intermittent]
- **Conditions**: [Any specific conditions that affect reproduction]
- **Attempts**: [X out of Y attempts successful]

---

## 📸 Evidence

### Screenshots/Videos
[Attach screenshots showing the issue. Annotate if helpful]
- Before: [Screenshot of normal state]
- After: [Screenshot of bug state]
- Video: [Link to screen recording if applicable]

### Error Messages
```
[Paste any error messages, console logs, or stack traces here]
```

### Browser Console Output
```javascript
// Paste relevant console errors or warnings
// Include network tab errors if relevant
```

### Network Activity
- Failed requests: [List any 4XX/5XX responses]
- Slow requests: [Any requests >3 seconds]
- Relevant headers: [If applicable]

---

## 🔍 Initial Investigation

### What We've Tried
- [ ] Cleared cache and cookies
- [ ] Tested in incognito/private mode
- [ ] Tested with different user account
- [ ] Tested on different network
- [ ] Checked recent deployments

### Suspected Cause
[Any hypothesis about the root cause based on investigation]

### Related Issues
- [Link to potentially related bugs]
- [Link to recent changes in the area]
- Recent deployments: [List if relevant]

---

## 💡 Proposed Solution

### Potential Fixes
1. [Potential solution 1]
2. [Potential solution 2]

### Workaround (if available)
[Describe temporary workaround users can use]

**Workaround Steps:**
1. [Step 1]
2. [Step 2]

---

## 📊 Impact Assessment

### Severity Matrix

| Factor | Rating | Justification |
|--------|--------|---------------|
| User Impact | [High/Medium/Low] | [Explanation] |
| Business Impact | [High/Medium/Low] | [Explanation] |
| Scope | [All users/Some/Few] | [Explanation] |
| Workaround Available | [Yes/No] | [Details] |

### Priority Recommendation
**Suggested Priority**: [P0/P1/P2/P3]

**Justification**: [Why this priority level]

---

## ✅ Definition of Done

### Bug is fixed when:
- [ ] Root cause identified and documented
- [ ] Fix implemented and code reviewed
- [ ] Unit tests added/updated
- [ ] Integration tests pass
- [ ] Regression testing completed
- [ ] Fix verified in staging environment
- [ ] Fix verified in production
- [ ] Monitoring added (if applicable)
- [ ] Documentation updated (if applicable)

### Verification Steps
1. [How QA will verify the fix - step 1]
2. [How QA will verify the fix - step 2]
3. [Expected result after fix]

---

## 🏷️ Labels & Classification

**Bug Type**: [UI/Functional/Performance/Security/Data]  
**Component**: [Authentication/Payment/Search/etc.]  
**Customer Reported**: [Yes/No]  
**Regression**: [Yes/No - if yes, worked in version X]  
**Browser Specific**: [Yes/No]  
**Device Specific**: [Yes/No]  

---

## 🔗 Additional Information

### Related Links
- PRD: [Link to product requirements]
- Design: [Link to design mockups]
- Previous occurrences: [Links if this is recurring]
- Customer tickets: [Support ticket links]

### Notes
[Any additional context, historical information, or relevant details]

---

## 📝 Template Usage Guide

### For Product Managers
1. Fill in all sections marked with brackets []
2. Provide clear business and user impact
3. Include reproduction steps you've verified
4. Attach evidence (screenshots are crucial)
5. Set appropriate priority based on impact

### For Developers
1. Check TL;DR section first
2. Follow exact reproduction steps
3. Note the reproduction rate
4. Check browser console output
5. Review related issues section

### For QA
1. Use reproduction steps for testing
2. Verify all items in Definition of Done
3. Test workaround if provided
4. Add additional test scenarios discovered

---

*Remember: A well-documented bug is a quickly-fixed bug. Take the extra minute to provide complete information.*