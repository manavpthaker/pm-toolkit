# Sprint Retrospective Analysis Prompt

## Purpose
Generate comprehensive sprint retrospective reports with data-driven insights, health metrics, and actionable recommendations.

## When to Use
- End of each sprint cycle
- Mid-sprint health checks
- Team performance reviews
- Process improvement initiatives

## Required Inputs
- Sprint metrics configuration file (JSON)
- Team capacity allocations
- Sprint dates and duration
- Definition of Done states

## Prompt Template

```markdown
# Sprint Retrospective Analysis Request

Please generate a polished, professional, and comprehensive sprint retrospective report using the following framework and inputs:

## Input Data Sources

1. Parse and analyze metrics from [CONFIG_FILE] configuration file
2. Apply the following Definition of Done states:
   - Done
   - Pull Request
   - Production
   - In Review
   - Selected for Development
   - Doing

## Analysis Requirements

### 1. Development Progress Analysis
- Calculate completion rate using revised Definition of Done states
- Track status distribution across development stages
- Analyze development flow patterns and bottlenecks
- Monitor progression through development phases

### 2. Team Capacity Utilization
Analyze workload based on team allocations:

```
[TEAM_MEMBER_1] (Role):
- Base Capacity: [X] hours
- Meeting Time: [Y] hours
- Focus: [Primary responsibilities], [Z]% allocation

[TEAM_MEMBER_2] (Role):
- Base Capacity: [X] hours
- Meeting Time: [Y] hours
- Focus: [Primary responsibilities], [Z]% allocation

[Add more team members as needed]
```

### 3. Strategic Initiative Tracking
Analyze ticket distribution across:
- [Initiative 1]
- [Initiative 2]
- [Initiative 3]
- Production Support & Operations
- Unplanned Work Impact

### 4. Risk and Health Assessment
Evaluate:
- Development blockers
- Code review pipeline status
- Technical dependencies
- Time tracking accuracy
- Unplanned work patterns

## Required Report Sections

Generate a report following this exact template structure:

```markdown
# Sprint Retrospective

Sprint Duration: [START_DATE] - [END_DATE]

## Team Retrospective

[Empty templates for team input]
- Start Doing
- Keep Doing
- Do Better

## 😍 Kudos & Shout Outs

[Empty template for team recognition]

## Retrospective Report

[Data-driven executive summary analyzing completion rate, key achievements, and challenges]

### Key Metrics

[Extract from configuration]
- Completion Rate with status indicator
- Unplanned Work percentage with status indicator
- Sprint Scope details
- Blocked Items summary

### Sprint Health Indicators

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Backlog Health | | | |
| Unplanned Work | | | |
| Strategic Progress | | | |
| Technical Debt | | | |

### Delivery Analysis

#### Work Distribution
[Table showing Tasks/Bugs/Spikes breakdown]

#### Team Workload Overview
[Table with member-specific metrics]

### Key Achievements

[Categorized achievements]
- Platform/Technical
- Customer Experience
- Process Improvements

### Risk Assessment

[Current risks with severity and mitigation]

### Strategic Alignment

[Progress on key initiatives]

### Recommendations

[Categorized recommendations]
- Process Improvements
- Technical Focus

### Looking Ahead

- Next Sprint Priorities
- Action Items
```

## Analysis Parameters

### Status Indicators
Use these indicators based on configuration thresholds:
- ✅ On Track/Complete
- ⚠️ At Risk/Warning
- ❌ Blocked/Critical

### Metric Thresholds
Reference configuration file for:
- Completion rate targets
- Unplanned work thresholds
- Capacity utilization limits
- Backlog health metrics

### Special Considerations

1. Development Flow Analysis
   - Track direct-to-production moves
   - Monitor review cycle variations
   - Identify blocking dependencies

2. Capacity Impact Factors
   - Account for cross-team support
   - Include production incident impact
   - Calculate review overhead

3. Process Change Monitoring
   - Note workflow adjustments
   - Track tool migration impact
   - Document team adaptations

## Output Requirements

1. Format Specifications
   - Use clear section hierarchy
   - Include status indicators
   - Create data tables where appropriate
   - Ensure markdown compatibility

2. Validation Requirements
   - Compare metrics against thresholds
   - Highlight significant deviations
   - Provide context for variations
   - Validate data completeness

3. Recommendations Focus
   - Process improvements
   - Capacity adjustments
   - Risk mitigation strategies
   - Next sprint preparation

Generate all analyses and metrics based on the configuration file data, maintaining professional formatting and ensuring all sections are complete and data-driven.
```

## Customization Guide

### Team Capacity Template
Replace the generic team member sections with your actual team:
- Add specific roles (Developer, Tech Lead, Architect, QA)
- Include actual capacity hours
- Define focus areas and allocation percentages

### Strategic Initiatives
Replace placeholder initiatives with your current projects:
- Major feature development
- Technical debt reduction
- Platform improvements
- Customer-facing enhancements

### Metric Thresholds
Adjust based on your team's standards:
- Completion rate: 80-90% typical target
- Unplanned work: <20% healthy threshold
- Technical debt: 15-20% recommended allocation

## Example Configuration

```json
{
  "sprint": {
    "name": "Sprint 2025.1",
    "start_date": "2025-01-01",
    "end_date": "2025-01-14"
  },
  "thresholds": {
    "completion_rate": {
      "good": 85,
      "warning": 70,
      "critical": 50
    },
    "unplanned_work": {
      "good": 15,
      "warning": 25,
      "critical": 40
    }
  },
  "team": {
    "members": [
      {
        "name": "Developer 1",
        "role": "Senior Developer",
        "capacity_hours": 60,
        "meeting_hours": 10
      }
    ]
  }
}
```

## Best Practices

1. **Data Accuracy**: Ensure all metrics are up-to-date before analysis
2. **Team Input**: Leave space for qualitative team feedback
3. **Action Items**: Make recommendations specific and assignable
4. **Follow-up**: Track action items from previous retrospectives
5. **Continuous Improvement**: Refine thresholds based on team performance

## Notes
- This prompt is designed for comprehensive sprint analysis
- Adapt the format to match your team's retrospective style
- Include both quantitative metrics and qualitative insights
- Focus on actionable improvements rather than just reporting