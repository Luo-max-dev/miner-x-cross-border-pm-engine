(() => {
  const textarea = document.querySelector('textarea[aria-label="File contents"]') || document.querySelector('textarea.cm-content') || document.querySelector('textarea');
  if (textarea) {
    textarea.value = `import os
from datetime import datetime
from typing import Dict, Any

class MemoryManager:
    """
    Miner-X Memory Manager: Integrates with self-improvement-skill.
    Logs learnings [LRN], errors [ERR], and reflections [REF] into the daily diary.
    """
    def __init__(self, agent_core_path: str = None):
        # Default to a local 'agent-core' directory if not provided
        if agent_core_path is None:
            agent_core_path = os.path.join(os.getcwd(), "agent-core")
            
        self.diary_dir = os.path.join(agent_core_path, "diary")
        self.today_file = os.path.join(self.diary_dir, f"{datetime.now().strftime('%Y-%m-%d')}.md")
        os.makedirs(self.diary_dir, exist_ok=True)

    def _log_to_diary(self, content: str):
        with open(self.today_file, "a") as f:
            f.write(f"\\n{content}\\n")

    def log_learning(self, category: str, detail: str, source: str = "Miner-X Discovery"):
        """Logs a successful discovery pattern or workflow improvement."""
        entry = (
            f"### [LRN] {category}: {detail}\\n"
            f"- **Date**: {datetime.now().isoformat()}\\n"
            f"- **Source**: {source}\\n"
            f"- **Status**: verified\\n"
        )
        self._log_to_diary(entry)

    def log_error(self, error_type: str, detail: str, target: str):
        """Logs a failure (e.g., scraping block, ABN mismatch)."""
        entry = (
            f"### [ERR] {error_type} at {target}\\n"
            f"- **Detail**: {detail}\\n"
            f"- **Severity**: medium\\n"
            f"- **Status**: pending\\n"
        )
        self._log_to_diary(entry)

    def log_reflection(self, summary: str, efficiency_gain: str):
        """Logs a reflection after a batch run."""
        entry = (
            f"### [REF] Miner-X Batch Reflection\\n"
            f"- **Summary**: {summary}\\n"
            f"- **Efficiency Gain**: {efficiency_gain}\\n"
        )
        self._log_to_diary(entry)

    def get_recent_learnings(self, days: int = 7) -> str:
        """Reads recent diary entries to inform current session (Pre-run optimization)."""
        # In a real implementation, this would scan the last N diary files.
        # For now, it's a placeholder to show the intent.
        return "Recent optimized keywords: 'Sustainable Roaster', 'Wholesale packaging Australia'.";`;
    textarea.dispatchEvent(new Event('input', { bubbles: true }));
    return "Value set";
  }
  return "Textarea not found";
})()