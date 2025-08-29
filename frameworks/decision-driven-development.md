# Decision-Driven Development Framework

**Purpose**: Ensure every piece of work enables specific decisions and maintains product leadership focus  
**Last Updated**: January 2025

---

## 🎯 Core Principle

> **Every piece of work must answer: "What decision will this enable us to make?"**

If that's not clear, the work isn't ready.

This framework transforms how teams approach product development by ensuring all efforts directly contribute to decision-making, avoiding research for research's sake, and maintaining clear product direction.

---

## 📐 The Framework

### The Five-Step Process

```mermaid
Product Direction → Decision Points → Targeted Investigation → Make Decision → Move Forward
```

1. **Product Direction First**
   - Define what we're building and why
   - Set clear success criteria
   - Establish user and business value

2. **Identify Decision Points**
   - What specific choices block progress?
   - Which decisions are critical vs nice-to-have?
   - What's the cost of delaying each decision?

3. **Targeted Investigation**
   - Only research what affects decisions
   - Time-box exploration efforts
   - Focus on decision-enabling data

4. **Make The Decision**
   - Don't wait for perfect information
   - Document decision rationale
   - Communicate clearly to all stakeholders

5. **Move Forward**
   - Decisions enable action, not more research
   - Build momentum through decisive action
   - Learn and adjust through execution

---

## 🎭 PM Altitude: Leadership vs Consultant Mode

### ✅ Product Leadership Mode (Correct Approach)

The PM operates as a product leader who:
- Sets direction before asking for feasibility
- Frames decisions that need to be made
- Defines success criteria before technical design
- Leads with business and user lens consistently
- Paints the "what" before diving into "how"

**Example Behaviors:**
- "Here's what we need to build and why..."
- "The decision we need to make is..."
- "Success looks like..."
- "Our users need this because..."

### ❌ Consultant Mode (Avoid)

The PM becomes a passive facilitator who:
- Reads from tickets instead of providing vision
- Lets team dictate product direction
- Gets lost in technical weeds
- Asks open-ended "research everything" questions
- Defaults to "let's see what we find out"

**Anti-pattern Behaviors:**
- "What do you all think we should do?"
- "Let's research all the options..."
- "The ticket says..."
- "What's technically feasible?"

---

## 📋 Implementation Guide

### Step 1: Frame Every Initiative

Before starting any work, answer:
1. What decision(s) will this work enable?
2. When must these decisions be made?
3. What happens if we don't decide?
4. What's the minimum information needed to decide?

### Step 2: Create Decision Documents

For each major decision, document:

```markdown
## Decision: [Name]

### Context
- **Current Situation**: [Where we are]
- **Problem**: [What needs solving]
- **Impact**: [Why this matters]

### Decision Required
- **The Question**: [Specific decision needed]
- **Options**: [List 2-4 viable options]
- **Constraints**: [Time, resources, technical]
- **Decision By**: [Date]

### Investigation Scope
- **Must Know**: [Critical information]
- **Nice to Know**: [Helpful but not blocking]
- **Out of Scope**: [What we won't investigate]

### Success Criteria
- **How we'll measure success**: [Metrics]
- **Definition of done**: [Clear endpoint]
```

### Step 3: Run Targeted Spikes

Structure investigative work as decision spikes:

```markdown
## Spike: [Investigation Name]

### Decision to Enable
"This spike will enable us to decide between [Option A] and [Option B]"

### Scope
- **In**: [What we'll investigate]
- **Out**: [What we won't investigate]
- **Timeboxed**: [X days maximum]

### Deliverable
- **Format**: [Recommendation document/Proof of concept/Data analysis]
- **Decision Criteria**: [How we'll choose]
```

---

## 🎯 PRD-First Methodology

### The Right Sequence

```
Product Vision → Draft PRD (70%) → Targeted Spikes → Harden PRD (100%) → Build
```

### Implementation Steps

1. **Create Product Phase Map**
   - V1 → V2 → V3 → V4 → V5 with business rationale
   - Clear value delivery at each phase
   - Dependencies and assumptions documented

2. **Draft PRD at 70%**
   - Product vision and user experience defined
   - Success criteria established
   - Known requirements documented
   - Gaps clearly marked for investigation

3. **Identify Decision Points**
   - Technical architecture choices
   - Third-party service selection
   - Performance vs. feature trade-offs
   - Build vs. buy decisions

4. **Create Focused Spikes**
   - Each spike answers one specific decision
   - Clear success/failure criteria
   - Time-boxed investigation
   - Actionable output required

5. **Harden PRD Progressively**
   - Spike outputs fill in remaining 30%
   - Decisions documented with rationale
   - Final PRD enables development without ambiguity

6. **Begin Development**
   - 100% requirements clarity
   - No exploratory development
   - Clear success metrics

---

## 📊 Decision Quality Checklist

Before proceeding with any work, validate:

- [ ] Can you state the decision in one sentence?
- [ ] Is it clear what choice will be made based on the output?
- [ ] Does the decision directly impact current or future product phases?
- [ ] Is the investigation scope narrow and specific?
- [ ] Will the output enable immediate action?
- [ ] Have you time-boxed the investigation?
- [ ] Is there a clear decision owner identified?
- [ ] Are success criteria measurable?

---

## 💼 Meeting Leadership Framework

### Kickoff Meetings (30 minutes)

**Agenda Template:**
1. **Business Problem** (2 min)
   - Why this matters now
   - Impact if not solved
   
2. **Product Vision** (3 min)
   - What we're building
   - User experience goals
   
3. **Success Criteria** (2 min)
   - How we measure success
   - Definition of done
   
4. **Phase Context** (3 min)
   - Where this fits in roadmap
   - Dependencies and sequencing
   
5. **Team Decisions** (15 min)
   - What choices we need to make
   - Who owns each decision
   - When decisions are needed
   
6. **Next Steps** (5 min)
   - Immediate actions
   - Decision timeline

### Daily Standups

Focus on decisions, not status:
- Decisions made yesterday
- Decisions needed today
- Blockers requiring PM input
- Alignment on direction

### Sprint Reviews

Structure around decisions:
1. Decisions made this sprint
2. Impact of those decisions
3. Upcoming decisions
4. Risks to decision timeline

---

## 🚫 Common Anti-Patterns

### 1. Research Sprawl
**Problem**: Investigating everything without clear decision points  
**Solution**: Define the decision first, then scope investigation

### 2. Analysis Paralysis
**Problem**: Waiting for perfect information before deciding  
**Solution**: Set decision deadlines and "good enough" criteria

### 3. Technical Rabbit Holes
**Problem**: Getting lost in implementation details before product decisions  
**Solution**: Maintain PM altitude - product decisions first

### 4. Orphaned Spikes
**Problem**: Investigations that don't lead to decisions  
**Solution**: Every spike must state its decision output upfront

### 5. Premature Solutioning
**Problem**: Jumping to technical solutions before product clarity  
**Solution**: 70% PRD before technical spikes

---

## 📈 Success Metrics

Track these to measure framework effectiveness:

### Velocity Metrics
- Decision cycle time (idea → decision → action)
- Percentage of spikes that enable decisions
- Time spent in research vs. building

### Quality Metrics
- Rework due to unclear requirements
- Pivot frequency after development starts
- Stakeholder alignment scores

### Team Health
- Clarity of direction ratings
- Decision confidence levels
- Meeting effectiveness scores

---

## 🔧 Tools and Templates

### Decision Log Template

| Date | Decision | Options Considered | Rationale | Owner | Impact |
|------|----------|-------------------|-----------|-------|--------|
| | | | | | |

### Spike Tracking

| Spike | Decision to Enable | Start | End | Status | Outcome |
|-------|-------------------|-------|-----|---------|---------|
| | | | | | |

### Phase Planning Matrix

| Phase | User Value | Business Value | Key Decisions | Dependencies |
|-------|------------|---------------|---------------|--------------|
| V1 | | | | |
| V2 | | | | |

---

## 💡 Quick Reference

### When to Use This Framework
- Starting new features or products
- Facing technical uncertainty
- Multiple stakeholders with different priorities
- Team spinning on research
- Unclear product direction

### Red Flags Requiring Intervention
- "Let's research everything first"
- "We need to explore all options"
- "What do you think we should build?"
- Spikes without decision outputs
- Technical discussions before product clarity

### Green Flags of Success
- "This will help us decide between X and Y"
- "Based on the spike, we're going with Option A"
- "The PRD clearly states what we're building"
- "We know exactly what success looks like"
- Steadily increasing velocity

---

## 🎯 Key Takeaways

1. **Every work item must enable a decision** - No exceptions
2. **Product direction comes first** - Technical feasibility follows
3. **Time-box all investigations** - Perfect information doesn't exist
4. **Document decisions with rationale** - Future you will thank you
5. **Maintain PM altitude** - Lead with product, not process

---

*This framework ensures teams maintain focus on outcomes rather than activities, accelerating delivery while maintaining product quality and team alignment.*