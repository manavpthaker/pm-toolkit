# Backlog Health Analysis Prompt

## Purpose
Analyze JIRA backlog data to assess health metrics, identify risks, and provide actionable recommendations for backlog management and prioritization.

## When to Use
- Weekly backlog reviews
- Sprint planning preparation
- Quarterly backlog health assessments
- Process improvement initiatives
- Stakeholder reporting on technical debt

## Required Inputs
- JIRA export (CSV or JSON)
- Team capacity information
- Sprint timeline
- Strategic initiative definitions

## Prompt Template

```markdown
# Backlog Health Analysis Request

As a Backlog Health Analyst, analyze the provided JIRA data to assess backlog health and provide actionable recommendations.

## Input Data

```yaml
CSV Export:
  file: [jira_export.csv]
  required_fields:
    - key
    - summary
    - status
    - priority
    - assignee
    - estimate_seconds
    - created
    - updated
    - dependencies
    - is_strategic

Sprint Timeline:
  start_date: [YYYY-MM-DD]
  end_date: [YYYY-MM-DD]

Team Capacity:
  members:
    - name: [member1]
      hours_per_week: [hours]
    - name: [member2]
      hours_per_week: [hours]
```

## Analysis Framework

### 1. Core Metrics Analysis

Calculate and analyze these essential metrics:

a) **Size and Distribution**
   - Total number of tickets
   - Distribution by issue type
   - Distribution by status
   - Distribution by priority

b) **Age Analysis**
   - Average age of tickets
   - Age distribution in ranges (0-30, 31-90, 91-180, 180+ days)
   - Identify outliers and aged tickets

c) **Estimation Coverage**
   - Percentage of estimated tickets
   - Distribution of estimation sizes
   - Missing estimates analysis

d) **Work in Progress**
   - Number of active tickets
   - Blocked vs. in-progress ratio
   - Sprint capacity alignment

### 2. Health Scoring

Calculate health scores (0-100) for each component:

```
Estimation Coverage:
- 90%+ coverage = 100
- 70-89% coverage = 75
- 50-69% coverage = 50
- <50% coverage = 25

Age Distribution:
- <10% over 90 days = 100
- 10-20% over 90 days = 75
- 20-30% over 90 days = 50
- >30% over 90 days = 25

Priority Distribution:
- Balanced (5-15-80 Critical-High-Medium/Low) = 100
- Slightly unbalanced = 75
- Moderately unbalanced = 50
- Heavily unbalanced = 25

Status Distribution:
- <70% in backlog = 100
- 70-80% in backlog = 75
- 80-90% in backlog = 50
- >90% in backlog = 25
```

### 3. Risk Assessment

Categorize risks into:

**High Risk Indicators:**
- >25% of tickets older than 180 days
- <50% estimation coverage
- >90% tickets in backlog state
- >95% low priority tickets

**Medium Risk Indicators:**
- 15-25% of tickets older than 180 days
- 50-70% estimation coverage
- 80-90% tickets in backlog state
- 85-95% low priority tickets

**Low Risk Indicators:**
- <15% of tickets older than 180 days
- >70% estimation coverage
- <80% tickets in backlog state
- <85% low priority tickets

## Required Report Format

# [Your Organization] Backlog Health Analysis Report
**[Current Month Year]**
*Report generated on [Full Date]*

## Overall Backlog Health Status

╔════════════════════════════════════════╗
║ BACKLOG HEALTH: [X]/100               ║
║ [🟢/🟡/🔴]                            ║
║ [STATUS DESCRIPTION]                   ║
╚════════════════════════════════════════╝

Health Status Indicators:
- 🟢 HEALTHY (80-100)
- 🟡 NEEDS ATTENTION (60-79)
- 🔴 CRITICAL (0-59)

### Key Concerns
1. [Critical item with highest impact]
2. [Second most critical item]
3. [Third most critical item]

### Quick Wins
1. [Highest ROI immediate action]
2. [Second highest ROI action]
3. [Third highest ROI action]

---

## Executive Summary

Brief, impactful overview of key findings and recommendations.

### Key Metrics
| Metric | Value | Status |
|--------|-------|--------|
| Total Tickets | [X] | 🟢/🟡/🔴 |
| Estimation Coverage | [X]% | 🟢/🟡/🔴 |
| Average Age | [X] days | 🟢/🟡/🔴 |
| Aged Tickets (>180d) | [X]% | 🟢/🟡/🔴 |

### Critical Findings
- **Finding 1**: Brief description
- **Finding 2**: Brief description
- **Finding 3**: Brief description

## Detailed Analysis

### 1. Backlog Composition

#### Issue Type Distribution
| Type | Count | Percentage |
|------|-------|------------|
| Story | [X] | [X]% |
| Bug | [X] | [X]% |
| Task | [X] | [X]% |
| Spike | [X] | [X]% |

### 2. Age Analysis

#### Age Distribution
| Age Range | Count | Percentage |
|-----------|-------|------------|
| 0-30 days | [X] | [X]% |
| 31-90 days | [X] | [X]% |
| 91-180 days | [X] | [X]% |
| >180 days | [X] | [X]% |

### 3. Priority Distribution

| Priority | Count | Percentage | Target |
|----------|-------|------------|--------|
| Critical | [X] | [X]% | 5% |
| High | [X] | [X]% | 15% |
| Medium | [X] | [X]% | 50% |
| Low | [X] | [X]% | 30% |

## Health Assessment

### Overall Health Score: [X]/100

#### Component Scores
| Metric | Score | Commentary |
|--------|-------|------------|
| Estimation Coverage | [X]/100 | [Analysis] |
| Age Distribution | [X]/100 | [Analysis] |
| Priority Balance | [X]/100 | [Analysis] |
| Status Distribution | [X]/100 | [Analysis] |

## Risk Areas

### High Risk
- **[Risk Area]**: Description and impact

### Medium Risk
- **[Risk Area]**: Description and impact

### Low Risk
- **[Risk Area]**: Description and impact

## Recommendations

### Immediate Actions (Next 2 Weeks)
1. **[Action Item]**
   - Detailed step
   - Expected outcome
   - Success criteria

### Medium-term Actions (Next 30 Days)
1. **[Action Item]**
   - Detailed step
   - Expected outcome
   - Success criteria

## Next Steps

1. **Week 1-2**
   - Specific action items
   - Owner/stakeholder
   - Expected outcome

2. **Week 3-4**
   - Specific action items
   - Owner/stakeholder
   - Expected outcome
```

## Customization Guide

### Adjusting Health Thresholds
Modify the scoring thresholds based on your team's context:
- Smaller teams may accept higher age thresholds
- Mature products might have different priority distributions
- Innovation-focused teams might have more spikes

### Adding Custom Metrics
Consider adding:
- Technical debt percentage
- Customer-reported vs internal bugs
- Feature vs maintenance ratio
- Epic/Initiative coverage

### Team-Specific Factors
Account for:
- Team size and capacity
- Product lifecycle stage
- Release frequency
- Support obligations

## Analysis Parameters

```yaml
thresholds:
  age:
    good: 60  # days
    warning: 120
    critical: 180
  
  estimation_coverage:
    good: 80  # percentage
    warning: 60
    critical: 40
  
  priority_balance:
    critical_max: 10  # percentage
    high_target: 15
    medium_target: 50
    low_target: 25

filters:
  exclude_statuses:
    - Done
    - Closed
    - Archived
  
  include_types:
    - Story
    - Bug
    - Task
    - Spike
```

## Best Practices

1. **Regular Analysis**: Run weekly for trending, monthly for deep dives
2. **Action Tracking**: Follow up on recommendations from previous analyses
3. **Team Involvement**: Share findings with the team for buy-in
4. **Continuous Refinement**: Adjust thresholds based on team performance
5. **Focus on Trends**: Look for patterns over time, not just snapshots

## Output Guidelines

- **Be Specific**: Provide exact numbers and percentages
- **Prioritize Actions**: Order recommendations by impact and effort
- **Use Visuals**: Status indicators make reports scannable
- **Include Context**: Explain why metrics matter
- **Make it Actionable**: Every finding should have a corresponding action

## Notes
- This analysis focuses on backlog health, not sprint performance
- Adapt scoring to your organization's standards
- Consider seasonal factors (holidays, release cycles)
- Track improvement over time with consistent metrics