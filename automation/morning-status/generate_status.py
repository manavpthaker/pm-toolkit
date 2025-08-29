#!/usr/bin/env python3
"""
Morning Status Generator - Creates daily PM status report.

This script generates a comprehensive morning status report by analyzing:
- Current sprint progress
- Blockers and critical items  
- Recent changes and updates
- Today's priorities

Usage:
    python generate_status.py
    python generate_status.py --output report.md
    python generate_status.py --format html
"""

import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import argparse

class MorningStatusGenerator:
    """Generates morning status reports for PM review."""
    
    def __init__(self, data_dir: Optional[str] = None):
        """Initialize the generator.
        
        Args:
            data_dir: Directory containing data files (optional)
        """
        self.data_dir = Path(data_dir) if data_dir else Path.cwd() / "data"
        self.today = datetime.now()
        self.yesterday = self.today - timedelta(days=1)
        
        self.emoji_map = {
            'critical': '🚨',
            'blocked': '🚧', 
            'in_progress': '🔄',
            'done': '✅',
            'new': '🆕',
            'attention': '⚠️',
            'sprint': '🏃',
            'meeting': '📅',
            'decision': '🎯'
        }
    
    def generate_status(self) -> str:
        """Generate the complete morning status report.
        
        Returns:
            Formatted status report as markdown string
        """
        report_sections = []
        
        # Header
        report_sections.append(self._generate_header())
        
        # Critical items
        critical = self._get_critical_items()
        if critical:
            report_sections.append(self._format_critical_section(critical))
        
        # Sprint progress
        sprint_data = self._get_sprint_progress()
        report_sections.append(self._format_sprint_section(sprint_data))
        
        # Recent changes
        changes = self._get_recent_changes()
        if changes:
            report_sections.append(self._format_changes_section(changes))
        
        # Today's focus
        focus = self._get_todays_focus()
        report_sections.append(self._format_focus_section(focus))
        
        # Decisions needed
        decisions = self._get_pending_decisions()
        if decisions:
            report_sections.append(self._format_decisions_section(decisions))
        
        return "\n\n".join(report_sections)
    
    def _generate_header(self) -> str:
        """Generate report header."""
        return f"""# PM Morning Status - {self.today.strftime('%Y-%m-%d')}
*Generated: {self.today.strftime('%I:%M %p')}*"""
    
    def _get_critical_items(self) -> List[Dict]:
        """Get critical and blocked items.
        
        Returns:
            List of critical items
        """
        # This would connect to your data source (JIRA, database, etc.)
        # For demo, returning sample data
        return [
            {
                'id': 'PROJ-123',
                'title': 'Payment processing failing for premium users',
                'status': 'blocked',
                'blocker': 'Waiting on third-party API fix',
                'impact': 'High - affecting 15% of transactions'
            },
            {
                'id': 'PROJ-456', 
                'title': 'Database migration for scaling',
                'status': 'critical',
                'deadline': 'Today EOD',
                'owner': 'Backend Team'
            }
        ]
    
    def _get_sprint_progress(self) -> Dict:
        """Get current sprint progress metrics.
        
        Returns:
            Sprint metrics dictionary
        """
        # Sample sprint data
        return {
            'sprint_name': 'Sprint 2025.1',
            'day': 5,
            'total_days': 10,
            'committed_points': 55,
            'completed_points': 22,
            'in_progress_points': 18,
            'blocked_points': 5,
            'at_risk_points': 8,
            'velocity_percentage': 40,
            'on_track': False
        }
    
    def _get_recent_changes(self) -> List[Dict]:
        """Get changes from last 24 hours.
        
        Returns:
            List of recent changes
        """
        return [
            {
                'type': 'scope_addition',
                'description': 'Added user analytics dashboard to sprint',
                'points': 5,
                'requester': 'Product'
            },
            {
                'type': 'completion',
                'description': 'Login refactor completed and deployed',
                'points': 8
            }
        ]
    
    def _get_todays_focus(self) -> Dict:
        """Get today's priorities and meetings.
        
        Returns:
            Today's focus items
        """
        return {
            'meetings': [
                {'time': '10:00 AM', 'title': 'Sprint Planning', 'required': True},
                {'time': '2:00 PM', 'title': 'Stakeholder Review', 'required': True}
            ],
            'priorities': [
                'Review and approve payment fix approach',
                'Unblock database migration team',
                'Finalize Q2 roadmap presentation'
            ],
            'code_reviews': 3,
            'pending_decisions': 2
        }
    
    def _get_pending_decisions(self) -> List[Dict]:
        """Get decisions that need PM input.
        
        Returns:
            List of pending decisions
        """
        return [
            {
                'title': 'Authentication provider selection',
                'options': ['Auth0', 'Custom implementation'],
                'deadline': 'Today',
                'impact': 'Blocks 3 frontend stories'
            },
            {
                'title': 'API rate limiting strategy',
                'options': ['Hard limits', 'Tiered approach', 'Pay-per-use'],
                'deadline': 'This week',
                'impact': 'Affects pricing model'
            }
        ]
    
    def _format_critical_section(self, items: List[Dict]) -> str:
        """Format critical items section."""
        lines = [f"## {self.emoji_map['critical']} Critical Items ({len(items)})"]
        
        for item in items:
            emoji = self.emoji_map.get(item['status'], '•')
            lines.append(f"\n### {emoji} [{item['id']}] {item['title']}")
            
            if 'blocker' in item:
                lines.append(f"- **Blocker**: {item['blocker']}")
            if 'impact' in item:
                lines.append(f"- **Impact**: {item['impact']}")
            if 'deadline' in item:
                lines.append(f"- **Deadline**: {item['deadline']}")
            if 'owner' in item:
                lines.append(f"- **Owner**: {item['owner']}")
        
        return "\n".join(lines)
    
    def _format_sprint_section(self, data: Dict) -> str:
        """Format sprint progress section."""
        progress_bar = self._create_progress_bar(data['velocity_percentage'])
        status_emoji = self.emoji_map['done'] if data['on_track'] else self.emoji_map['attention']
        
        return f"""## {self.emoji_map['sprint']} Sprint Progress

**{data['sprint_name']}** - Day {data['day']}/{data['total_days']}

### Velocity: {data['velocity_percentage']}% {status_emoji}
{progress_bar}

### Points Breakdown
- {self.emoji_map['done']} **Completed**: {data['completed_points']}/{data['committed_points']} points
- {self.emoji_map['in_progress']} **In Progress**: {data['in_progress_points']} points
- {self.emoji_map['blocked']} **Blocked**: {data['blocked_points']} points
- {self.emoji_map['attention']} **At Risk**: {data['at_risk_points']} points

**Projection**: {'On track to complete' if data['on_track'] else '⚠️ Behind schedule - intervention needed'}"""
    
    def _format_changes_section(self, changes: List[Dict]) -> str:
        """Format recent changes section."""
        lines = [f"## {self.emoji_map['new']} Recent Changes (Last 24 Hours)"]
        
        for change in changes:
            if change['type'] == 'scope_addition':
                emoji = self.emoji_map['attention']
                prefix = "Scope Added"
            elif change['type'] == 'completion':
                emoji = self.emoji_map['done']
                prefix = "Completed"
            else:
                emoji = '•'
                prefix = "Changed"
            
            lines.append(f"- {emoji} **{prefix}**: {change['description']}")
            if 'points' in change:
                lines.append(f"  - Points: {change['points']}")
            if 'requester' in change:
                lines.append(f"  - Requested by: {change['requester']}")
        
        return "\n".join(lines)
    
    def _format_focus_section(self, focus: Dict) -> str:
        """Format today's focus section."""
        lines = [f"## {self.emoji_map['meeting']} Today's Focus"]
        
        # Meetings
        lines.append("\n### Meetings")
        for meeting in focus['meetings']:
            req = " *(Required)*" if meeting.get('required') else ""
            lines.append(f"- **{meeting['time']}**: {meeting['title']}{req}")
        
        # Priorities
        lines.append("\n### Top Priorities")
        for i, priority in enumerate(focus['priorities'], 1):
            lines.append(f"{i}. {priority}")
        
        # Quick stats
        lines.append("\n### Quick Stats")
        lines.append(f"- Code reviews pending: {focus['code_reviews']}")
        lines.append(f"- Decisions needed: {focus['pending_decisions']}")
        
        return "\n".join(lines)
    
    def _format_decisions_section(self, decisions: List[Dict]) -> str:
        """Format pending decisions section."""
        lines = [f"## {self.emoji_map['decision']} Decisions Needed"]
        
        for decision in decisions:
            lines.append(f"\n### {decision['title']}")
            lines.append(f"- **Options**: {', '.join(decision['options'])}")
            lines.append(f"- **Deadline**: {decision['deadline']}")
            lines.append(f"- **Impact**: {decision['impact']}")
        
        return "\n".join(lines)
    
    def _create_progress_bar(self, percentage: int, width: int = 20) -> str:
        """Create a text-based progress bar.
        
        Args:
            percentage: Progress percentage (0-100)
            width: Width of progress bar in characters
            
        Returns:
            Text progress bar
        """
        filled = int(width * percentage / 100)
        empty = width - filled
        return f"[{'█' * filled}{'░' * empty}]"
    
    def save_report(self, content: str, output_path: Optional[str] = None):
        """Save report to file.
        
        Args:
            content: Report content
            output_path: Output file path (optional)
        """
        if not output_path:
            output_path = f"status_{self.today.strftime('%Y%m%d')}.md"
        
        Path(output_path).write_text(content)
        print(f"Report saved to: {output_path}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='Generate PM morning status report')
    parser.add_argument('--output', '-o', help='Output file path')
    parser.add_argument('--data-dir', '-d', help='Data directory path')
    parser.add_argument('--format', '-f', choices=['markdown', 'html'], 
                       default='markdown', help='Output format')
    
    args = parser.parse_args()
    
    # Generate report
    generator = MorningStatusGenerator(data_dir=args.data_dir)
    report = generator.generate_status()
    
    # Output
    if args.output:
        generator.save_report(report, args.output)
    else:
        print(report)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())