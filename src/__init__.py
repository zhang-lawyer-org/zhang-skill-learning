"""
九章-技能自学习引擎
Skill Learning Engine

核心能力:
- 从案例自动学习 (Auto Learning)
- 使用期间自我改进 (Self-Improvement)
- 跨技能知识迁移 (Knowledge Transfer)

对标: Hermes Skills System
"""

from .learning_engine import SkillLearningEngine, LegalSkill, get_learning_engine

__version__ = "1.0.0"
__all__ = ["SkillLearningEngine", "LegalSkill", "get_learning_engine"]
